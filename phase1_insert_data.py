import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="abhinav@123",
    database="student_project"
)
cursor=conn.cursor()
query='insert into students(id,name,age,marks,city,attendance) values (%s,%s,%s,%s,%s,%s)'
values=[
    (1,'asish',23,90,'delhi',93),
    (2,'balaji',24,73,'mumbai',80),
    (3,'charan',20,80,'bangalore',62),
    (4,'deo',19,63,'hyderabad',75),
    (5,'ganesh',25,64,'delhi',49),
    (6,'hari',18,94,'mumbai',85),
    (7,'ian',27,73,'bangalore',70),
    (8,'jaswanth',20,59,'hyderabad',95),
    (9,'karan',23,66,'delhi',93),
    (10,'lohith',24,88,'mumbai',71),
]
cursor.executemany(query,values)
conn.commit()
conn.close()