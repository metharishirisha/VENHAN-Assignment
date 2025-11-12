🚀

📚 VENHAN Library Management System (Python)

A simple console-based Library Management System built using Python and Object-Oriented Programming (OOP) principles.
This project demonstrates how to design modular classes, handle data in memory, and simulate real-world operations such as borrowing and returning books.

🧭 Table of Contents

Overview

Features

Tech Stack

Project Structure

Setup Instructions

How to Run

Sample Menu

Example Usage

Future Enhancements

Author

🧩 Overview

The VENHAN Library Management System is a Python-based console application that enables librarians and users to:

Manage books and borrowers

Borrow and return books

Track due dates and overdue books

Practice core OOP concepts in Python

This project uses in-memory storage (lists) — no external database — making it simple and beginner-friendly.

✨ Features

✅ Add, update, and remove books
✅ Search for books by title, author, or genre
✅ Add and manage borrowers
✅ Borrow and return books
✅ Automatic due date generation (14 days from borrow date)
✅ Check for overdue books
✅ Simple and clear console-based interface

🛠 Tech Stack
Tool	Purpose
Python 3.8+	Core programming language
datetime	Handling due dates and overdue checks
Git	Version control
VS Code / PyCharm	Development environment
📁 Project Structure
library-management-python/
├── src/
│   ├── book.py          # Book class definition
│   ├── borrower.py      # Borrower class definition
│   ├── library.py       # Library class with main logic
├── main.py              # Entry point with console menu
├── README.md            # Project documentation
└── .gitignore           # Ignore unnecessary files (e.g., __pycache__)

⚙️ Setup Instructions
1️⃣ Clone the repository
git clone https://github.com/<your-username>/library-management-python.git
cd library-management-python

2️⃣ Verify Python installation
python --version

3️⃣ Run the application
python main.py

▶️ How to Run

When you run the app, you’ll see:

VENHAN Library - Python
1) List books
2) Search books
3) Add book
4) Update book
5) Remove book
6) List borrowers
7) Add borrower
8) Borrow book
9) Return book
10) List overdue
0) Exit
>


Type a number to select an operation.

🧠 Example Usage
➕ Add Book
Enter title: Python Basics
Enter author: John Doe
Enter ISBN: 12345
Enter genre: Programming
Enter quantity: 5

👤 Add Borrower
Enter name: Alice
Enter contact: alice@gmail.com
Enter membership ID: B001

📖 Borrow Book
Enter membership ID: B001
Enter ISBN: 12345
Book borrowed successfully. Due date: 2025-11-26

🔁 Return Book
Enter membership ID: B001
Enter ISBN: 12345
Book returned successfully!

🚀 Future Enhancements

Add database support (SQLite or MongoDB)

Add a GUI using Tkinter or PyQt

Add user authentication

Generate reports for borrowed/overdue books

Email notifications for due reminders

👩‍💻 Author

Methari Shirisha
📧 metharishirisha7@gmail.com

💻 Built as part of the VENHAN Backend Assignment