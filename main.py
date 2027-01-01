"""
Project: OOP Wrapper - Employee Management System
Language: Python 3
Concepts: Classes, Objects, Encapsulation, Inheritance, Method Overriding,
          Constructor Overloading (using default arguments/class methods),
          super(), isinstance(), and a menu-driven interface.
"""

class Person:
    """Base class containing common personal information."""

    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age

    def display(self):
        print("\nPerson Details")
        print(f"Name : {self.name}")
        print(f"Age  : {self.age}")


class Employee(Person):
    """Employee class extends Person and keeps sensitive data encapsulated."""

    def __init__(self, name="Unknown", age=0, employee_id="N/A", salary=0.0):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = float(salary)

    # Getter methods
    def get_employee_id(self):
        return self.__employee_id

    def get_salary(self):
        return self.__salary

    # Setter methods
    def set_employee_id(self, employee_id):
        if not str(employee_id).strip():
            raise ValueError("Employee ID cannot be empty.")
        self.__employee_id = str(employee_id).strip()

    def set_salary(self, salary):
        salary = float(salary)
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = salary

    def display(self):
        print("\nEmployee Details")
        print(f"Name        : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Employee ID : {self.__employee_id}")
        print(f"Salary      : Rs. {self.__salary:,.2f}")


class Manager(Employee):
    """Manager is an Employee with an additional department attribute."""

    def __init__(self, name="Unknown", age=0, employee_id="N/A",
                 salary=0.0, department="General"):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        print("\nManager Details")
        print(f"Name        : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Employee ID : {self.get_employee_id()}")
        print(f"Salary      : Rs. {self.get_salary():,.2f}")
        print(f"Department  : {self.department}")


class Developer(Employee):
    """Developer is an Employee with a programming language attribute."""

    def __init__(self, name="Unknown", age=0, employee_id="N/A",
                 salary=0.0, programming_language="Python"):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        print("\nDeveloper Details")
        print(f"Name                 : {self.name}")
        print(f"Age                  : {self.age}")
        print(f"Employee ID          : {self.get_employee_id()}")
        print(f"Salary               : Rs. {self.get_salary():,.2f}")
        print(f"Programming Language : {self.programming_language}")


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def read_age():
    while True:
        try:
            age = int(input("Enter Age: "))
            if 0 <= age <= 120:
                return age
            print("Please enter an age between 0 and 120.")
        except ValueError:
            print("Please enter a valid whole number.")


def read_salary():
    while True:
        try:
            salary = float(input("Enter Salary (Rs.): "))
            if salary >= 0:
                return salary
            print("Salary cannot be negative.")
        except ValueError:
            print("Please enter a valid amount.")


def create_person():
    name = read_text("Enter Name: ")
    age = read_age()
    person = Person(name, age)
    print(f"\nPerson created successfully: {person.name}, Age: {person.age}")
    return person


def create_employee():
    name = read_text("Enter Name: ")
    age = read_age()
    employee_id = read_text("Enter Employee ID: ")
    salary = read_salary()
    employee = Employee(name, age, employee_id, salary)
    print(f"\nEmployee created successfully: {employee.name}")
    return employee


def create_manager():
    name = read_text("Enter Name: ")
    age = read_age()
    employee_id = read_text("Enter Employee ID: ")
    salary = read_salary()
    department = read_text("Enter Department (e.g. HR, Sales, Finance): ")
    manager = Manager(name, age, employee_id, salary, department)
    print(f"\nManager created successfully: {manager.name}")
    return manager


def create_developer():
    name = read_text("Enter Name: ")
    age = read_age()
    employee_id = read_text("Enter Employee ID: ")
    salary = read_salary()
    language = read_text("Enter Programming Language (e.g. Python, Java): ")
    developer = Developer(name, age, employee_id, salary, language)
    print(f"\nDeveloper created successfully: {developer.name}")
    return developer


def show_details(records):
    if not records:
        print("\nNo records available. Please create a record first.")
        return

    print("\nChoose details to show:")
    print("1. All Records")
    print("2. Person")
    print("3. Employee")
    print("4. Manager")
    print("5. Developer")

    choice = input("Enter your choice: ").strip()
    class_map = {
        "2": Person,
        "3": Employee,
        "4": Manager,
        "5": Developer
    }

    if choice == "1":
        selected = records
    elif choice in class_map:
        selected = [item for item in records if isinstance(item, class_map[choice])]
        # Person is a parent class, so this option also includes its child classes.
        if choice == "2":
            selected = [item for item in records if type(item) is Person]
    else:
        print("Invalid choice.")
        return

    if not selected:
        print("\nNo matching records found.")
        return

    for number, item in enumerate(selected, start=1):
        print(f"\n----- Record {number} -----")
        item.display()


def main():
    records = []

    print("=" * 48)
    print("       EMPLOYEE MANAGEMENT SYSTEM")
    print("          OOP WRAPPER PROJECT")
    print("=" * 48)

    while True:
        print("\nChoose an operation:")
        print("1. Create a Person")
        print("2. Create an Employee")
        print("3. Create a Manager")
        print("4. Create a Developer")
        print("5. Show Details")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            records.append(create_person())
        elif choice == "2":
            records.append(create_employee())
        elif choice == "3":
            records.append(create_manager())
        elif choice == "4":
            records.append(create_developer())
        elif choice == "5":
            show_details(records)
        elif choice == "6":
            print("\nExiting the system. Thank you!")
            print("Goodbye!")
            break
        else:
            print("\nInvalid choice. Please select an option from 1 to 6.")


if __name__ == "__main__":
    main()
