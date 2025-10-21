SELECT s.student,
       sub.subject_name,
       ROUND(AVG(r.rate), 2) AS avg_grade
FROM students AS s
JOIN rating AS r ON s.id = r.student_id
JOIN subjects AS sub ON r.subject_id = sub.id
WHERE sub.subject_name = 'Економіка'
GROUP BY s.id, sub.subject_name
ORDER BY avg_grade DESC
LIMIT 1;