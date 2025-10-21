SELECT s.student, ROUND(AVG(r.rate), 2) AS avg_grade
FROM students AS s
JOIN rating AS r ON s.id = r.student_id
GROUP BY s.id
ORDER BY avg_grade DESC
LIMIT 5;

