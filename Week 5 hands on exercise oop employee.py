class Employee:
    def __init__(self, name, id_number, department, job_title):
        self.name = name
        self.id_number = id_number
        self.department = department
        self.job_title = job_title
    
    # Getter methods
    def get_name(self):
        return self.name
    
    def get_id_number(self):
        return self.id_number
    
    def get_department(self):
        return self.department
    
    def get_job_title(self):
        return self.job_title
    
    # Setter methods
    def set_name(self, name):
        self.name = name
    
    def set_id_number(self, id_number):
        self.id_number = id_number
    
    def set_department(self, department):
        self.department = department
    
    def set_job_title(self, job_title):
        self.job_title = job_title


# Create three Employee objects
employee1 = Employee("Susan Meyers", 47899, "Accounting", "Vice President")
employee2 = Employee("Mark Jones", 39119, "IT", "Programmer")
employee3 = Employee("Joy Rogers", 81774, "Manufacturing", "Engineer")

# Display employee information
print(f"Employee 1: {employee1.get_name()}, ID: {employee1.get_id_number()}, "
      f"Department: {employee1.get_department()}, Job Title: {employee1.get_job_title()}")
print(f"Employee 2: {employee2.get_name()}, ID: {employee2.get_id_number()}, "
      f"Department: {employee2.get_department()}, Job Title: {employee2.get_job_title()}")
print(f"Employee 3: {employee3.get_name()}, ID: {employee3.get_id_number()}, "
      f"Department: {employee3.get_department()}, Job Title: {employee3.get_job_title()}")