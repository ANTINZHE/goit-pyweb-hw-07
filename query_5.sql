SELECT t.teacher,
       sub.subject_name
FROM subjects AS sub
JOIN teachers AS t ON sub.teacher_id = t.id
WHERE t.teacher = 'Martin Ramirez'
GROUP BY t.id, sub.subject_name