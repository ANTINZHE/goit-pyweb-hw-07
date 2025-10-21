SELECT g.group_name,
       s.student
FROM students AS s
JOIN groups AS g ON s.group_id = g.id
WHERE g.group_name = 'PK-11'
GROUP BY g.id, s.student;
