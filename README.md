# Assignment 6 - Contact Management System

## Student Details
- **Name:** Anshuman Malik
- **Roll No:** 2401010086
- **Course:** Web Programming with Python and Javascript Lab
- **Assignment:** Experiment 6

## Project Overview
This project is a simple **Contact Management System** made using **Flask**. It performs basic CRUD operations without using any database. Contact data is stored in a Python list, which makes the project easy to understand and suitable for lab work.

## Features
- View all contacts on the home page
- Add a new contact
- Edit existing contact details
- Delete a contact
- Search contacts by name or phone number
- Basic CSS styling for a clean user interface

## Project Structure
```text
contact_management_system/
├── app.py
├── README.md
├── static/
│   └── style.css
└── templates/
    ├── add_contact.html
    ├── base.html
    ├── edit_contact.html
    └── index.html
```

## How to Run the Project
1. Open the project folder in terminal.
2. Install Flask:

```bash
pip install flask
```

3. Run the application:

```bash
python app.py
```

4. Open the browser and visit:

```text
http://127.0.0.1:5000/
```

## Notes
- This project uses in-memory storage, so data will reset whenever the server is restarted.
- The code is written in a simple and readable way with comments for better understanding.

## Academic Integrity Statement
This assignment has been prepared in an original, student-friendly format for lab submission. If any external source is referred to later, it should be added here properly.
