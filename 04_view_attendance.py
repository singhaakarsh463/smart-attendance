import sqlite3
from tabulate import tabulate

# Connect to the attendance database
conn = sqlite3.connect('attendance.db')
cursor = conn.cursor()

# Fetch all rows
cursor.execute("SELECT * FROM attendance ORDER BY date DESC, time DESC")
rows = cursor.fetchall()

# Check if empty
if not rows:
    print("⚠️  No attendance records found.")
else:
    # Display neatly using tabulate (optional, requires pip install tabulate)
    try:
        from tabulate import tabulate
        print(tabulate(rows, headers=["ID", "Name", "Date", "Time"], tablefmt="fancy_grid"))
    except:
        # Simple fallback
        print("ID | Name | Date | Time")
        print("-" * 40)
        for row in rows:
            print(row)

conn.close()
