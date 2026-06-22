from database import get_connection


def add_expense():

    try:

        amount = float(input("Enter Amount: "))
        category = input("Enter Category: ")
        description = input("Enter Description: ")
        expense_date = input("Enter Date (YYYY-MM-DD): ")

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO expenses
        (amount, category, description, expense_date)
        VALUES (%s, %s, %s, %s)
        """

        values = (
            amount,
            category,
            description,
            expense_date
        )

        cursor.execute(query, values)
        connection.commit()

        print("Expense added successfully!")

    except Exception as e:

        print("Error:", e)

    finally:

        if 'cursor' in locals():
            cursor.close()

        if 'connection' in locals():
            connection.close()


def view_expenses():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses")

    expenses = cursor.fetchall()

    print("\n===== EXPENSE RECORDS =====")

    for expense in expenses:

        print(f"""
Expense ID  : {expense[0]}
Amount      : {expense[1]}
Category    : {expense[2]}
Description : {expense[3]}
Date        : {expense[4]}
------------------------------
""")

    cursor.close()
    connection.close()



def update_expense():

    expense_id = int(input("Enter Expense ID: "))

    amount = float(input("Enter New Amount: "))
    category = input("Enter New Category: ")
    description = input("Enter New Description: ")
    expense_date = input("Enter New Date (YYYY-MM-DD): ")

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE expenses
    SET amount=%s,
        category=%s,
        description=%s,
        expense_date=%s
    WHERE expense_id=%s
    """

    values = (
        amount,
        category,
        description,
        expense_date,
        expense_id
    )

    cursor.execute(query, values)
    connection.commit()

    if cursor.rowcount > 0:
        print("Expense updated successfully!")
    else:
        print("Expense ID not found!")

    cursor.close()
    connection.close()


def delete_expense():

    expense_id = int(input("Enter Expense ID: "))

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    DELETE FROM expenses
    WHERE expense_id=%s
    """

    cursor.execute(query, (expense_id,))
    connection.commit()

    if cursor.rowcount > 0:
        print("Expense deleted successfully!")
    else:
        print("Expense ID not found!")

    cursor.close()
    connection.close()

def total_spending():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT SUM(amount)
    FROM expenses
    """

    cursor.execute(query)

    result = cursor.fetchone()

    if result and result[0] is not None:
        print(f"\nTotal Spending: ₹{result[0]}")
    else:
        print("No expense records found!")

    cursor.close()
    connection.close()


def highest_expense():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT *
    FROM expenses
    ORDER BY amount DESC
    LIMIT 1
    """

    cursor.execute(query)

    expense = cursor.fetchone()

    if expense:

        print(f"""
Highest Expense

Expense ID  : {expense[0]}
Amount      : {expense[1]}
Category    : {expense[2]}
Description : {expense[3]}
Date        : {expense[4]}
""")

    else:
        print("No expense records found!")

    cursor.close()
    connection.close()


def category_summary():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT category,
           SUM(amount)
    FROM expenses
    GROUP BY category
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n===== CATEGORY SUMMARY =====")

    for row in results:

        print(f"""
Category : {row[0]}
Total    : ₹{row[1]}
----------------------
""")

    cursor.close()
    connection.close()


def expense_count():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT COUNT(*)
    FROM expenses
    """

    cursor.execute(query)

    result = cursor.fetchone()

    print(f"\nTotal Expense Records: {result[0]}")

    cursor.close()
    connection.close()


while True:

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Total Spending")
    print("6. Highest Spending")
    print("7. Category Summary")
    print("8. Expense Count")
    print("9. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        update_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        total_spending()

    elif choice == "6":
        highest_expense()

    elif choice == "7":
        category_summary()

    elif choice == "8":
        expense_count()

    elif choice == "9":
        print("Exiting...")
        break

    else:
        print("Invalid Choice!")






