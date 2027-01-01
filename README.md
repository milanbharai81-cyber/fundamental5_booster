# OOP Wrapper - Employee Management System

**Course:** Python - Data Science  
**Project Type:** Object-Oriented Programming (OOP)  
**Language:** Python 3

## 1. Project Overview

The Employee Management System is a menu-driven Python console application. It demonstrates object-oriented programming by creating and displaying Person, Employee, Manager, and Developer records.

## 2. Objectives

- Understand classes and objects.
- Use inheritance to create specialized classes.
- Demonstrate method overriding.
- Protect employee ID and salary using encapsulation.
- Use `super()` to call parent-class methods.
- Use `isinstance()` to identify object types.
- Demonstrate constructor overloading using default arguments and class methods/constructor variations.
- Build a simple menu-driven console interface.

## 3. Project Structure

```text
OOP_Wrapper_Employee_Management_System/
├── main.py
└── README.md
└── output.png
```

## 4. Classes

### Person (Base Class)
Stores the person's name and age and provides a `display()` method.

### Employee (Derived Class)
Inherits from `Person`. It adds employee ID and salary. The employee ID and salary are private attributes and are accessed through getter and setter methods.

### Manager (Derived Class)
Inherits from `Employee`, adds a department, and overrides `display()`.

### Developer (Derived Class)
Inherits from `Employee`, adds a programming language, and overrides `display()`.

## 5. OOP Concepts Used

| Concept | Implementation |
|---|---|
| Class and Object | `Person`, `Employee`, `Manager`, `Developer` |
| Inheritance | Employee inherits Person; Manager and Developer inherit Employee |
| Encapsulation | Private `__employee_id` and `__salary` |
| Getter and Setter | Methods to read and update private attributes |
| Method Overriding | Child classes provide their own `display()` |
| `super()` | Child constructors call the parent constructor |
| `isinstance()` | Used while filtering records by class |
| Constructor variations | Default arguments allow objects to be initialized with different sets of values |

## 6. How to Run

1. Install Python 3.
2. Open the project folder in VS Code or IDLE.
3. Open `main.py`.
4. Run the file:

```bash
python main.py
```

No external Python packages are required.

## 7. Menu Options

1. Create a Person
2. Create an Employee
3. Create a Manager
4. Create a Developer
5. Show Details
6. Exit

Records remain available while the program is running. They are not saved to a database or file.

## 8. Sample Test

```text
EMPLOYEE MANAGEMENT SYSTEM

1. Create a Person
2. Create an Employee
3. Create a Manager
4. Create a Developer
5. Show Details
6. Exit

Enter your choice: 3
Enter Name: Alice Johnson
Enter Age: 40
Enter Employee ID: M950
Enter Salary (Rs.): 50000
Enter Department: Sales

Manager created successfully: Alice Johnson
```

## 9. Assumptions and Limitations

- Name, ID, department, and programming language cannot be empty.
- Age must be between 0 and 120.
- Salary must be zero or greater.
- Data is stored in memory and is cleared when the application exits.
- This is an educational console project, not a production HR system.

## 10. Conclusion

This project demonstrates the main concepts of Python OOP through a simple Employee Management System. It provides practice with class design, inheritance, encapsulation, method overriding, and user input.

## 11. Future Improvements

- Store records in a CSV file or database.
- Add update and delete options.
- Add employee ID duplicate checking.
- Add a graphical user interface.
