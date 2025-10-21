SELECT g.group_name,
       sub.subject_name,
       ROUND(AVG(r.rate), 2) AS avg_grade
FROM rating AS r
JOIN students AS s ON r.student_id = s.id
JOIN groups AS g ON s.group_id = g.id
JOIN subjects AS sub ON r.subject_id = sub.id
WHERE sub.subject_name = 'Економіка'
GROUP BY g.id, sub.subject_name
ORDER BY avg_grade DESC;
