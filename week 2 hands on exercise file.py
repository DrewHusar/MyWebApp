def print_states_desc(states_list):
    # Sort the list in descending order (Z to A)
    states_list.sort(reverse=True)
    
    print("States in descending order:")
    for state in states_list:
        print(state)


def main():
    states = []  # (3) Create list

    try:
        # (2) Open file for reading
        file = open("states.txt", "r")

        # (4) Read each line and store in list
        for line in file:
            state = line.strip()  # remove newline characters
            states.append(state)

        file.close()

        # (5) Call function to print in descending order
        print_states_desc(states)

    except FileNotFoundError:
        print("Error: The file 'states.txt' was not found.")
    except Exception as e:
        print("An error occurred:", e)


# Run the program
main()