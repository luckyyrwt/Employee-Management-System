# Employee Management System

A web-based Employee Management System built using Python Flask and AWS services.

## Technologies Used
- Python
- Flask
- MySQL
- AWS EC2
- Amazon RDS

## Features
- View all employees
- Add new employees
- Delete employee records
- Display total employee count
- Store employee data in AWS RDS MySQL

## AWS Architecture
- EC2 hosts the Flask application.
- Amazon RDS stores employee data in MySQL.
- Flask connects the application to the database.

## Project Structure

```text
Employee-Management-System/
├── app.py
├── db.py
├── requirements.txt
├── .gitignore
├── README.md
├── screenshots/
└── templates/
    ├── index.html
    └── add.html
```


#SCREENSHOTS


### Employee Dashboard
![Employee Dashboard](screenshots/management_dashboard.png)

### Add Employee
![Add Employee](screenshots/add_interface.png)

### AWS EC2 Instance
![AWS EC2](screenshots/ec2.png)

### AWS RDS Database
![AWS RDS](screenshots/rds.png)
