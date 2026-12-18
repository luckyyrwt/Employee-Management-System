# Project Deployment Commands

## Purpose

This file contains the important Linux, Python, AWS and Git commands used during the deployment of the Employee Management System.

Each command is explained in simple English to understand its purpose and how it was used in the project.

The commands are arranged in the same order as the project setup and deployment process.

---

## 1. EC2 Instance Connection

SSH (Secure Shell) is used to connect to a remote EC2 instance securely from a local machine.

### Command

```bash
ssh -i "key-pair.pem" ubuntu@<EC2-Public-IP>
```

### Explanation

- `ssh` – Connects to a remote server securely.
- `-i` – Specifies the private key file.
- `key-pair.pem` – EC2 private key used for authentication.
- `ubuntu` – Default username for Ubuntu EC2 instances.
- `EC2-Public-IP` – Public IP address of the EC2 instance.

---

## 2. Linux Package and MySQL Setup

After connecting to the EC2 instance, we updated the package list and installed the required Python and MySQL tools.

### 2.1 Package Installation

**Commands**

```bash
sudo apt update
sudo apt install python3-pip
sudo apt install python3.14-venv
sudo apt install mysql-client
```

**Explanation**

- `sudo apt update` – Updates the package list.
- `sudo apt install python3-pip` – Installs the Python package manager.
- `sudo apt install python3.14-venv` – Installs the tool required to create Python virtual environments.
- `sudo apt install mysql-client` – Installs the MySQL command-line client to connect to a MySQL database.

### 2.2 Connect to AWS RDS MySQL

**Command**

```bash
mysql -h <RDS-Endpoint> -u admin -p
```

**Explanation**

- `mysql` – Starts the MySQL command-line client.
- `-h` – Specifies the RDS endpoint.
- `-u` – Specifies the database username.
- `-p` – Prompts for the database password.

### 2.3 Database Setup

**Create Database**

```sql
CREATE DATABASE master;
```

Creates a database named `master`.

**Select Database**

```sql
USE master;
```

Selects the database for performing SQL operations.

**Create Employee Table**

```sql
CREATE TABLE employees (
    empno INT PRIMARY KEY,
    ename VARCHAR(50),
    salary FLOAT
);
```

Creates an employee table with employee number, employee name and salary columns.

**Explanation**

- `empno INT PRIMARY KEY` – Stores employee numbers and uniquely identifies each employee.
- `ename VARCHAR(50)` – Stores employee names up to 50 characters.
- `salary FLOAT` – Stores salary values.

---

## 3. Project Directory and File Structure

First, we created a project directory to keep all application files organized in one place.

### Commands

```bash
mkdir emp_projects
cd emp_projects
mkdir templates
```

### Explanation

- `mkdir emp_projects` – Creates the main project directory.
- `cd emp_projects` – Moves into the project directory.
- `mkdir templates` – Creates a folder to store HTML template files.

### Project Files

We created the following files for the application:

| File | Purpose |
|---|---|
| `app.py` | Handles Flask routes and application logic. |
| `db.py` | Manages the connection to the AWS RDS MySQL database. |
| `requirements.txt` | Stores the required Python packages. |
| `templates/index.html` | Displays the employee dashboard. |
| `templates/add.html` | Contains the form to add new employees. |

### Project Structure

```text
emp_projects/
│
├── app.py
├── db.py
├── requirements.txt
│
└── templates/
    ├── index.html
    └── add.html
```


---

## 4. Python Virtual Environment Setup

A virtual environment is used to manage project dependencies separately from the system Python installation.

### 4.1 Create Virtual Environment

**Command**

```bash
python3 -m venv venv
```

**Explanation**

- `python3` – Runs Python 3.
- `-m venv` – Uses Python's virtual environment module.
- `venv` – Creates a virtual environment named `venv`.

### 4.2 Activate Virtual Environment

**Command**

```bash
source venv/bin/activate
```

**Explanation**

Activates the virtual environment so that installed packages are managed separately for this project.

### 4.3 Install Required Packages

**Commands**

```bash
pip install flask
pip install mysql-connector-python
```

**Explanation**

- `pip install flask` – Installs Flask to build the web application.
- `pip install mysql-connector-python` – Installs the Python library used to connect Flask with the MySQL database.</Writing

---

## 5. Flask Application Setup and Execution

After installing the required Python packages, we configured the Flask application to connect with the MySQL database.

### 5.1 Database Configuration (`db.py`)

The `db.py` file contains the database connection function used to connect the Flask application with AWS RDS MySQL.

### 5.2 Application Configuration (`app.py`)

The `app.py` file handles the main application logic and defines the following routes:

- `/` – Displays all employee records.
- `/add` – Adds a new employee.
- `/delete/<id>` – Deletes an employee record.

It also creates the employee table if it does not already exist.

### 5.3 Run the Flask Application

**Command**

```bash
python app.py
```

**Explanation**

- `python app.py` – Starts the Flask application.
- The application listens on port `5000`.
- `host='0.0.0.0'` allows access from outside the EC2 instance, subject to network and security group rules.

### 5.4 Access the Application

Open the following URL in a web browser:

```text
http://<EC2-Public-IP>:5000
```

This opens the Employee Management System dashboard.

---

## 6. AWS Security Group Configuration

A Security Group acts as a virtual firewall for an EC2 instance. It controls incoming and outgoing network traffic.

### Inbound Rules

We configured inbound rules to allow the required connections to the EC2 instance.

| Type | Port | Purpose |
|---|---:|---|
| SSH | 22 | Allows secure remote access to EC2. |
| Custom TCP | 5000 | Allows access to the Flask application. |

### Explanation

- **Port 22:** Used to connect to the EC2 instance through SSH.
- **Port 5000:** Used to access the Flask application through a web browser.

### Application URL

```text
http://<EC2-Public-IP>:5000
```


---

## 7. Git and GitHub Deployment

Git is a version control system used to track changes in project files. GitHub is an online platform used to store and share Git repositories.

### 7.1 Initialize Git Repository

```bash
git init
```

- Initializes a new Git repository in the current project directory.
- Allows Git to track changes in project files.
- Creates a hidden `.git` directory.

### 7.2 Configure Git User

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

- `git config` – Configures Git settings.
- `--global` – Applies the settings to all Git repositories for the current system user.
- `user.name` – Sets the name displayed in Git commits.
- `user.email` – Sets the email associated with Git commits.

### 7.3 Check Repository Status

```bash
git status
```

- Displays the current status of the repository.
- Shows modified, untracked and staged files.
- Helps check which files are ready to be committed.

### 7.4 Add Project Files to Staging Area

```bash
git add .
```

- Adds all new and modified files in the current directory to the staging area.
- The staging area contains files selected for the next commit.

### 7.5 Commit Changes

```bash
git commit -m "Initial commit - Employee Management System"
```

- Saves the staged changes as a commit.
- `-m` is used to provide a message describing the changes.
- A commit creates a record of the project's current state.

### 7.6 Rename the Default Branch

```bash
git branch -M main
```

- Renames the current branch to `main`.
- `-M` forces the rename if required.
- `main` is the branch used for the project on GitHub.

### 7.7 Connect Local Repository to GitHub

```bash
git remote add origin <GitHub-Repository-URL>
```

- Connects the local Git repository to the remote GitHub repository.
- `remote` manages connections to remote repositories.
- `add` adds a new remote connection.
- `origin` is the default name given to the remote repository.
- The repository URL identifies the GitHub project.

### 7.8 Push Project to GitHub

```bash
git push -u origin main
```

- Uploads local commits to the GitHub repository.
- `push` sends local commits to the remote repository.
- `origin` specifies the remote repository.
- `main` specifies the branch to upload.
- u sets the upstream branch, making future pushes easier.

7.9 Upload Future Changes

Whenever changes are made to the project, use:

git status
git add .
git commit -m "Update project"
git push

git status – Checks the modified files.

git add . – Adds the changes to the staging area.

git commit – Saves the changes in Git history.

git push – Uploads the new commits to GitHub.

7.10 Synchronize Local and Remote Repositories

git pull --rebase origin main

Downloads the latest commits from the GitHub repository.

--rebase applies local commits on top of the updated remote history.

Used when the remote repository contains changes that are not present in the local repository.

8. Git Ignore Configuration

A .gitignore file tells Git which files and folders should not be tracked or uploaded to GitHub.

.gitignore File

venv/
.env
__pycache__/
*.pyc

Explanation

venv/ – Excludes the Python virtual environment folder because it can be recreated using project dependencies.

.env – Prevents environment files containing sensitive configuration or credentials from being uploaded.

__pycache__/ – Excludes Python-generated cache folders.

*.pyc – Excludes compiled Python files.

The requirements.txt file is uploaded instead of the venv/ folder. It contains the Python packages required to run the application.
