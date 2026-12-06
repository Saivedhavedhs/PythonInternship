import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="saivedha@123",
    database="internship_db"
)
cursor = conn.cursor()

batch_input = input("Enter batch name: ")

query = """
    SELECT interns.intern_id, interns.name
    FROM interns
    INNER JOIN batches ON interns.batch_id = batches.batch_id
    WHERE batches.batch_name = %s
"""

cursor.execute(query, (batch_input,))
results = cursor.fetchall()

if results:
    print(f"Interns in {batch_input}:")
    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}")
else:
    print("No interns found for this batch.")

cursor.close()
conn.close()
