create database student_project;
use student_project;
CREATE TABLE students(
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    marks INT,
    city VARCHAR(50),
    attendance INT
);
select * from students;