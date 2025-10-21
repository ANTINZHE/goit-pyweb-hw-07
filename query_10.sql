SELECT sub.subject_name,
       s.student,
       t.teacher
FROM rating AS r
JOIN subjects AS sub ON r.subject_id = sub.id
JOIN students AS s ON r.student_id = s.id
JOIN teachers AS t ON sub.teacher_id = t.id
WHERE s.student = 'Kristina Pacheco' AND t.teacher = 'Martin Ramirez'
GROUP BY s.id, sub.subject_name