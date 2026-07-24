import sqlite3
connection=sqlite3.connect('Naresh_it_employee1.db')
cursor=connection.cursor()
data=cursor.execute("select * from Naresh_it_employee")
for row in data:
    print(row)