SELECT s.student,
       sub.subject_name
FROM rating AS r
JOIN subjects AS sub ON r.subject_id = sub.id
JOIN students AS s ON r.student_id = s.id
WHERE s.student = 'Kristina Pacheco'
GROUP BY s.id, sub.subject_name