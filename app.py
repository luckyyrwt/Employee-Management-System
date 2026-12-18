from flask import Flask, render_template, request, redirect
from db import get_connection

app = Flask(__name__)

# Create employee table
def create_table():
    con = get_connection()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS employee (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100),
            salary DECIMAL(10,2)
        )
    """)

    con.commit()
    cur.close()
    con.close()


# Home page - Display employees
@app.route('/')
def index():
    con = get_connection()
    cur = con.cursor(dictionary=True)

    cur.execute("SELECT * FROM employee")
    employees = cur.fetchall()

    cur.close()
    con.close()

    return render_template("index.html", employees=employees)


# Add employee
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        salary = request.form['salary']

        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO employee(name, email, salary)
            VALUES (%s, %s, %s)
        """, (name, email, salary))

        con.commit()
        cur.close()
        con.close()

        return redirect('/')

    return render_template("add.html")


# Delete employee
@app.route('/delete/<int:id>')
def delete(id):
    con = get_connection()
    cur = con.cursor()

    cur.execute("DELETE FROM employee WHERE id=%s", (id,))

    con.commit()
    cur.close()
    con.close()

    return redirect('/')


if __name__ == '__main__':
    create_table()
    app.run(host='0.0.0.0', port=5000, debug=False)
