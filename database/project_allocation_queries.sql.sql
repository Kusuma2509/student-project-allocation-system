CREATE DATABASE project_allocation;
USE project_allocation;
CREATE TABLE students(
    student_id VARCHAR(20) PRIMARY KEY,
    student_name VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(100)
);
INSERT INTO students
VALUES(
'22CS001',
'Kusuma',
'kusuma@gmail.com',
'12345'
);
SELECT * FROM students;

CREATE TABLE projects(
    project_id VARCHAR(20) PRIMARY KEY,
    title VARCHAR(255),
    domain VARCHAR(100),
    description TEXT,
    status VARCHAR(20)
);

INSERT INTO projects VALUES
('P001','AI Resume Screening','AI',
'Resume ranking system using AI',
'Available'),

('P002','Smart Attendance System','Machine Learning',
'Attendance using face recognition',
'Available'),

('P003','Hospital Management System','Web Development',
'Hospital records management',
'Available');

SELECT * FROM projects;
SHOW TABLES;
CREATE TABLE allocations (
    allocation_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    project_id VARCHAR(20)
);
select * from allocations ;
SET SQL_SAFE_UPDATES=0;
DELETE FROM allocations;

UPDATE projects
SET status='Available';

DESCRIBE projects;

INSERT INTO projects
(project_id,title,domain,description,status)
VALUES

('P004','AI Resume Screening','AI',
'Automated resume screening using AI','Available'),

('P005','Student Attendance System','Python',
'Attendance management system','Available'),

('P006','Library Management System','Web',
'Library management application','Available'),

('P007','Hospital Management System','Web',
'Hospital patient management system','Available'),

('P008','Online Examination System','Python',
'Online exam portal','Available'),

('P009','Face Recognition Attendance','AI',
'Attendance using face recognition','Available'),

('P010','E-Commerce Website','Web',
'Online shopping platform','Available'),

('P011','Chatbot Assistant','AI',
'Customer support chatbot','Available'),

('P012','Weather Forecast App','Python',
'Weather prediction application','Available'),

('P013','Employee Management System','Database',
'Manage employee records','Available');

SELECT * FROM projects;

DELETE FROM projects;