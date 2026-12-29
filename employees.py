import sqlite3
from contextlib import closing

from employee import Employee


def add_employee(db, employee):
    with db:
        db.execute(
            "INSERT INTO employees (first, last, pay) VALUES (:first, :last, :pay)",
            vars(employee),
        )


def find_by_last_name(db, last):
    # Bind the value separately so names with apostrophes work too.
    cursor = db.execute("SELECT first, last, pay FROM employees WHERE last = ?", (last,))
    return cursor.fetchall()


def update_pay(db, employee, amount):
    with db:
        db.execute(
            "UPDATE employees SET pay = :amount WHERE first = :first AND last = :last",
            {"amount": amount, "first": employee.first, "last": employee.last},
        )


def remove_employee(db, employee):
    with db:
        db.execute(
            "DELETE FROM employees WHERE first = :first AND last = :last",
            {"first": employee.first, "last": employee.last},
        )


def main():
    # Start with an empty database each time the script runs.
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE employees (first TEXT, last TEXT, pay INTEGER)")
        john = Employee("John", "Doe", 80000)
        jane = Employee("Jane", "Doe", 90000)
        add_employee(db, john)
        add_employee(db, jane)
        print(find_by_last_name(db, "Doe"))

        update_pay(db, jane, 95000)
        remove_employee(db, john)
        print(find_by_last_name(db, "Doe"))


if __name__ == "__main__":
    main()
