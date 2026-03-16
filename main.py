import mysql.connector
mydb = mysql.connector.connect(
  host="127.0.0.1",
  user="root",
  password="Nisha@20",
  port = 3306, #for Mamp users
  database='MySQL Workbench'
)
print(mydb)
