create database StudentDb;

use StudentDb;

create table student(student_id int primary key auto_increment,
                        name varchar(100),
                        age int,
                        course varchar(100),
                        mark int);

desc student;

select * from student;