# Library Management System

## Project Description
The Library Management System is a simple Python console-based application used to manage library members, books, digital resources, and borrowing records.

## Features
- Add and view library members.
- Add and view books and digital resources.
- Issue resources to members.
- Return borrowed resources.
- Calculate fines for overdue resources.
- Generate a reconciliation report.
- Save and load data using a JSON file.

## OOP Concepts Used
1. **Classes and Objects:** Used to represent members, resources, and loans.
2. **Inheritance:** Book and DigitalResource inherit from the Resource class.
3. **Polymorphism:** Different resource types have different loan periods and fine rates.
4. **Composition:** Loan objects contain references to Member and Resource objects.

## Technologies Used
- Python 3
- JSON
- VS Code

## How to Run
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python3 main.py
```

## How to Run Tests

```bash
python3 -m unittest discover -s tests -v
```

## Data Storage
The application stores member, resource, and loan information in `data/library_data.json`.