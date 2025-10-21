SELECT s.student,
       r.rate,
       g.group_name,
       sub.subject_name
FROM rating AS r
JOIN students AS s ON r.student_id = s.id
JOIN groups AS g ON s.group_id = g.id
JOIN subjects AS sub ON r.subject_id = sub.id
WHERE g.group_name = 'PK-11' AND sub.subject_name = "Психологія"
GROUP BY g.id, s.student