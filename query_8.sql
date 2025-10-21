SELECT t.teacher,
       sub.subject_name,
       ROUND(AVG(r.rate), 2) AS avg_grade
FROM rating AS r
JOIN subjects AS sub ON r.subject_id = sub.id
JOIN teachers AS t ON sub.teacher_id = t.id
WHERE t.teacher = 'Martin Ramirez'
GROUP BY t.id, sub.subject_name