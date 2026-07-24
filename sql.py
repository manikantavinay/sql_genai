import sqlite3
connection=sqlite3.connect('Naresh_it_employee1.db')
cursor=connection.cursor()
table_info="""create table Naresh_it_employee("employee_name varchar(20)", "employee_role varchar(30)", "employee_salary float");"""
cursor.execute(table_info)

cursor.execute("insert into Naresh_it_employee values('mani','Software Engineer',50000)")
cursor.execute("insert into Naresh_it_employee values('kumar','data science',60000)")
cursor.execute("insert into Naresh_it_employee values('bulli raju','devoops',70000)")
cursor.execute("insert into Naresh_it_employee values('manohar','software engineer',90000)")
cursor.execute("insert into Naresh_it_employee values('vinay','data analyst',80000)")
cursor.execute("insert into Naresh_it_employee values('sai','software engineer',100000)")
cursor.execute("insert into Naresh_it_employee values('prasad','software engineer',110000)")

connection.commit()
connection.close()


