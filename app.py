import os
import pymysql
from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv
load_dotenv()
app = Flask(__name__)
def get_db_connection():
   return pymysql.connect(
       host=os.environ["DB_HOST"],
       user=os.environ["DB_USER"],
       password=os.environ["DB_PASSWORD"],
       database=os.environ["DB_NAME"],
       port=int(os.getenv("DB_PORT", "3306")),
       cursorclass=pymysql.cursors.DictCursor,
       connect_timeout=5
   )
# SELECT: Read all employees
@app.route("/")
def home():
   connection = get_db_connection()
   try:
       with connection.cursor() as cursor:
           cursor.execute(
               """
               SELECT employee_id, employee_name, department, email, salary
               FROM employees
               ORDER BY employee_id
               """
           )
           employees = cursor.fetchall()
       return render_template("index.html", employees=employees)
   finally:
       connection.close()
# INSERT: Add a new employee
@app.route("/add", methods=["POST"])
def add_employee():
   name = request.form["employee_name"]
   department = request.form["department"]
   email = request.form["email"]
   salary = request.form["salary"]
   connection = get_db_connection()
   try:
       with connection.cursor() as cursor:
           cursor.execute(
               """
               INSERT INTO employees (employee_name, department, email, salary)
               VALUES (%s, %s, %s, %s)
               """,
               (name, department, email, salary)
           )
       connection.commit()
   finally:
       connection.close()
   return redirect(url_for("home"))
# UPDATE: Modify an existing employee
@app.route("/update/<int:employee_id>", methods=["POST"])
def update_employee(employee_id):
   name = request.form["employee_name"]
   department = request.form["department"]
   email = request.form["email"]
   salary = request.form["salary"]
   connection = get_db_connection()
   try:
       with connection.cursor() as cursor:
           cursor.execute(
               """
               UPDATE employees
               SET employee_name = %s, department = %s, email = %s, salary = %s
               WHERE employee_id = %s
               """,
               (name, department, email, salary, employee_id)
           )
       connection.commit()
   finally:
       connection.close()
   return redirect(url_for("home"))
# DELETE: Remove an employee
@app.route("/delete/<int:employee_id>", methods=["POST"])
def delete_employee(employee_id):
   connection = get_db_connection()
   try:
       with connection.cursor() as cursor:
           cursor.execute(
               "DELETE FROM employees WHERE employee_id = %s",
               (employee_id,)
           )
       connection.commit()
   finally:
       connection.close()
   return redirect(url_for("home"))
if __name__ == "__main__":
   app.run(host="0.0.0.0", port=5000, debug=False)
