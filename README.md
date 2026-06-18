# Student Project Allocation System

## Project Overview

The Student Project Allocation System is a web application developed using Flask and MySQL. It allows students to log in, browse available projects, search projects, and select a project. Once a project is selected, it becomes locked and the student cannot select another project.

## Features

> Student Login Authentication ,
> Invalid Login Validation ,
> Project Bank ,
> Project Search ,
> Project Selection Confirmation ,
> One Project Per Student ,
> Project Locking ,
> Student Dashboard ,
> Session Management ,
> Logout Functionality .

## Technologies Used

> Python ,
> Flask ,
> MySQL ,
> HTML ,
> CSS .

## Database Tables

### Students

> student_id ,
> student_name ,
> password

### Projects

> project_id ,
> title ,
> domain ,
> description ,
> status

### Allocations

> student_id ,
> project_id

## Installation

1. Install Python
2. Install dependencies:

pip install flask mysql-connector-python

3. Create the MySQL database
4. Create the required tables
5. Update the database password in app.py
6. Run:

python app.py

7. Open:

http://127.0.0.1:5000/

## Screenshots

Add screenshots of:

> Login Page ,
> Invalid Login Message ,
> Dashboard ,
> Project Bank ,
> Search Functionality ,
> Project Confirmation Page

## Author

Kusuma N
