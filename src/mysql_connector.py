import mysql.connector as ms;

con = ms.connect(
    host="localhost",
    user="root",
    database="lmsp",  # name your database here
    passwd="123456"  # enter your mysql passwd here
)


if con.is_connected():
    print("database connected")
else:
    print("connection unsuccessful")
