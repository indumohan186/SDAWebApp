from database.db import get_connection

#function to return all sales from sql table "Sales"
def get_all_sales():
    conn = get_connection() #function defined in databse/db.py -> this function returns connection to the database
    cursor = conn.cursor() #acts as a control panel for executing queries

    cursor.execute("Select Id, productname,quantity,price from Sales")
    rows = cursor.fetchall()

    conn.close()
    return rows 

def get_sales_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ProductName, SUM(Quantity) AS TotalSold
        FROM Sales
        GROUP BY ProductName
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


