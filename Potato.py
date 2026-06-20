import asyncio
import inspect
import threading
import time
import uuid
from collections import defaultdict, deque
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Optional, Set, Tuple

#!/usr/bin/env python3
"""
Reactive Dataflow Engine with async/sync compute support, incremental recomputation,
cycle detection, memoization and change watchers.

Drop into: C:/Users/drewb/OneDrive/Desktop/CIAT college master folder/python/Potato.py
Run: python Potato.py
"""

import concurrent.futures

# --- Core Dataflow Node ----------------------------------------------------------------------

@dataclass
class Node:
    id: str
    compute: Optional[Callable[..., Any]] = None  # None => input node (set externally)
    deps: List[str] = field(default_factory=list)
    value: Any = None
    version: int = 0
    dirty: bool = True
    last_error: Optional[BaseException] = None
    watchers: List[Callable[['Node'], None]] = field(default_factory=list)

    def __repr__(self):
        return f"Node({self.id!s}, v={self.value!r}, ver={self.version}, dirty={self.dirty})"


# --- Graph Manager ---------------------------------------------------------------------------

class DataflowGraph:
    def __init__(self, max_workers: int = None):
        self.nodes: Dict[str, Node] = {}
        self.dependents: Dict[str, Set[str]] = defaultdict(set)
        self.lock = threading.RLock()
        self.executor = concurrent.futures.ThreadPoolExecutor(max_workers=max_workers)
        self.loop = asyncio.new_event_loop()
        t = threading.Thread(target=self.loop.run_forever, daemon=True)
        t.start()
        # Memoization of compute based on dep versions: (node_id, tuple(dep_versions)) -> (value, version)
        self._memo: Dict[Tuple[str, Tuple[int, ...]], Tuple[Any, int]] = {}
        self._global_version = 0

    def add_node(self, node_id: Optional[str] = None, compute: Optional[Callable[..., Any]] = None, deps: Optional[Iterable[str]] = None):
        with self.lock:
            nid = node_id or str(uuid.uuid4())
            if nid in self.nodes:
                raise KeyError(f"Node {nid} already exists")
            node = Node(nid, compute, list(deps) if deps else [])
            self.nodes[nid] = node
            for d in node.deps:
                self.dependents[d].add(nid)
            return nid

    def connect(self, node_id: str, deps: Iterable[str]):
        with self.lock:
            if node_id not in self.nodes:
                raise KeyError(node_id)
            for d in deps:
                if d not in self.nodes:
                    raise KeyError(d)
            # clear old dependents
            for old in self.nodes[node_id].deps:
                self.dependents[old].discard(node_id)
            self.nodes[node_id].deps = list(deps)
            for d in deps:
                self.dependents[d].add(node_id)
            self.mark_dirty(node_id)

    def set_input(self, node_id: str, value: Any):
        with self.lock:
            if node_id not in self.nodes:
                raise KeyError(node_id)
            node = self.nodes[node_id]
            if node.compute is not None:
                raise RuntimeError("set_input only allowed on input nodes (compute=None)")
            changed = node.value != value
            node.value = value
            if changed:
                node.version = self._next_version()
                node.dirty = False
                self._notify_watchers(node)
                # propagate
                self._mark_downstream_dirty(node_id)
                # kick off async recompute
                asyncio.run_coroutine_threadsafe(self.recompute([node_id]), self.loop)

    def add_watcher(self, node_id: str, cb: Callable[[Node], None]):
        with self.lock:
            self.nodes[node_id].watchers.append(cb)

    def _notify_watchers(self, node: Node):
        for cb in list(node.watchers):
            try:
                cb(node)
            except Exception:
                pass

    def _mark_downstream_dirty(self, node_id: str):
        q = deque(self.dependents.get(node_id, []))
        visited = set()
        while q:
            nid = q.popleft()
            if nid in visited:
                continue
            visited.add(nid)
            n = self.nodes[nid]
            n.dirty = True
            for dd in self.dependents.get(nid, []):
                q.append(dd)

    def _next_version(self) -> int:
        self._global_version += 1
        return self._global_version

    # --- Recompute algorithm -----------------------------------------------------------------

    async def recompute(self, changed_nodes: Optional[Iterable[str]] = None, timeout: Optional[float] = None):
        """
        Perform incremental recomputation for nodes affected by changed_nodes.
        If changed_nodes is None, recompute all dirty nodes.
        """
        with self.lock:
            if changed_nodes:
                affected = set()
                for nid in changed_nodes:
                    affected.add(nid)
                    affected.update(self._collect_downstream(nid))
            else:
                affected = {nid for nid, n in self.nodes.items() if n.dirty}
            # determine subgraph needing recomputation (exclude pure inputs that aren't dirty)
            to_recompute = [nid for nid in affected if self.nodes[nid].compute is not None]
            if not to_recompute:
                return

            order = self._topological_order(to_recompute)
        # execute in topo order, allowing async compute
        try:
            await asyncio.wait_for(self._execute_order(order), timeout=timeout)
        except asyncio.TimeoutError:
            print("Recompute timed out")

    async def _execute_order(self, order: List[str]):
        for nid in order:
            node = self.nodes[nid]
            # evaluate based on dep versions snapshot
            dep_versions = tuple(self.nodes[d].version for d in node.deps)
            key = (nid, dep_versions)
            if key in self._memo:
                val, ver = self._memo[key]
                node.value = val
                node.version = ver
                node.dirty = False
                node.last_error = None
                self._notify_watchers(node)
                continue

            # prepare args
            args = [self.nodes[d].value for d in node.deps]
            try:
                res = node.compute(*args) if node.compute else None
                if inspect.isawaitable(res):
                    res = await res
                elif callable(res) and inspect.iscoroutinefunction(res):
                    # rare: compute returned a coroutine function; call it
                    res = await res(*args)
                # if compute is blocking but CPU-core heavy, it's caller's job to use async-friendly compute; allow offloading:
            except Exception as e:
                node.last_error = e
                node.dirty = False
                # don't change version on error; notify watchers
                self._notify_watchers(node)
                continue

            # if result is coroutine-like but not awaited, treat as value; store
            node.value = res
            node.version = self._next_version()
            node.dirty = False
            node.last_error = None
            self._memo[key] = (res, node.version)
            self._notify_watchers(node)

    def _collect_downstream(self, node_id: str) -> Set[str]:
        q = deque(self.dependents.get(node_id, []))
        visited = set()
        while q:
            nid = q.popleft()
            if nid in visited:
                continue
            visited.add(nid)
            for d in self.dependents.get(nid, []):
                q.append(d)
        return visited

    def _topological_order(self, targets: Iterable[str]) -> List[str]:
        # Kahn's algorithm restricted to subgraph reachable from targets' dependencies
        subnodes = set()
        q = deque(targets)
        while q:
            n = q.popleft()
            if n in subnodes:
                continue
            subnodes.add(n)
            for d in self.nodes[n].deps:
                q.append(d)
        # compute in-degree within subgraph
        indeg = {n: 0 for n in subnodes}
        adj = defaultdict(list)
        for n in subnodes:
            for d in self.nodes[n].deps:
                if d in subnodes:
                    indeg[n] += 1
                    adj[d].append(n)
        # Kahn
        zero = deque([n for n, deg in indeg.items() if deg == 0])
        order = []
        while zero:
            n = zero.popleft()
            order.append(n)
            for m in adj[n]:
                indeg[m] -= 1
                if indeg[m] == 0:
                    zero.append(m)
        if len(order) != len(subnodes):
            cyc = subnodes - set(order)
            raise RuntimeError(f"Cycle detected among nodes: {cyc}")
        # Filter to nodes that need compute (compute != None) and are dirty
        final = [n for n in order if self.nodes[n].compute is not None and self.nodes[n].dirty]
        return final

    # utility: awaitable helper to run a blocking function in threadpool
    async def run_blocking(self, fn: Callable[..., Any], *args, **kwargs):
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(self.executor, lambda: fn(*args, **kwargs))

    # simple debug print
    def dump(self):
        with self.lock:
            for nid, n in self.nodes.items():
                print(n)

# --- Example Usage ---------------------------------------------------------------------------

if __name__ == "__main__":
    # Instantiate graph
    g = DataflowGraph()

    # Input nodes
    a = g.add_node("a", compute=None)
    b = g.add_node("b", compute=None)

    # Simple computed nodes
    def add(x, y):
        return x + y

    def mul(x, y):
        return x * y

    sum_id = g.add_node("sum", compute=add, deps=[a, b])
    prod_id = g.add_node("prod", compute=mul, deps=[a, b])

    # Async heavy computation that consumes sum and prod
    async def heavy(sumv, prodv):
        # simulate async IO / heavy op
        await asyncio.sleep(0.2)
        return {"score": sumv * 0.6 + prodv * 0.4, "sum": sumv, "prod": prodv, "ts": time.time()}

    heavy_id = g.add_node("heavy", compute=heavy, deps=[sum_id, prod_id])

    # Watchers
    def watch(node: Node):
        print(f"[watch] {node.id} => value={node.value!r} version={node.version} error={node.last_error}")

    for nid in [a, b, sum_id, prod_id, heavy_id]:
        g.add_watcher(nid, watch)

    # Set inputs
    g.set_input(a, 2)
    g.set_input(b, 3)

    # Give background loop time to compute
    time.sleep(0.5)

    # Update one input and show incremental recompute
    print("---- Update a to 5 ----")
    g.set_input(a, 5)
    time.sleep(0.5)

    # Demonstrate cycle detection
    print("---- Introducing a cycle (will raise) ----")
    try:
        # create node C depends on heavy
        c = g.add_node("c", compute=lambda x: x["score"] * 2, deps=[heavy_id])
        # now connect heavy to depend on c -> cycle
        g.connect(heavy_id, deps=[sum_id, prod_id, c])
        # mark an input changed to trigger recompute
        g.set_input(b, 7)
        time.sleep(0.5)
    except RuntimeError as e:
        print("Cycle detected as expected:", e)

    # Dump final state
    print("---- Final graph dump ----")
    g.dump()
    # shutdown executor and event loop
    g.executor.shutdown(wait=False)
    g.loop.call_soon_threadsafe(g.loop.stop)