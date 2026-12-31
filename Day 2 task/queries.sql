-- 1. Show all students
SELECT * FROM students;

-- 2. Students who passed
SELECT name, marks FROM students WHERE marks >= 50;

-- 3. Each student with their class name
SELECT s.name, c.class_name, s.marks
FROM students s
JOIN classes c ON s.class_id = c.class_id;

-- 4. Average marks in each class
SELECT class_id, AVG(marks) AS average_marks
FROM students
GROUP BY class_id;

-- 5. Number of students who passed in each class
SELECT c.class_name, COUNT(*) AS passed
FROM students s
JOIN classes c ON s.class_id = c.class_id
WHERE s.marks >= 50
GROUP BY c.class_name;
