from faker import Faker
from random import randint, choice, sample
from datetime import date
from database import SessionLocal
from models import Group, Student, Teacher, Subject, Grade
from sqlalchemy import text



fake = Faker("uk_UA")  # українська локалізація

NUM_STUDENTS = 40
NUM_GROUPS = 3
NUM_TEACHERS = 4
NUM_SUBJECTS = 6
MIN_GRADES = 10
MAX_GRADES = 20

# Створення сесії
session = SessionLocal()
session.execute(text("TRUNCATE TABLE grades, subjects, students, teachers, groups RESTART IDENTITY CASCADE;"))
session.commit()
print("Clearing tables")

# Генерація груп
groups = [Group(name=f"PK-{i+11}") for i in range(NUM_GROUPS)]
session.add_all(groups)
session.commit()
print(f"Groups created")


# Генерація викладачів
teachers = [Teacher(name=fake.name()) for _ in range(NUM_TEACHERS)]
session.add_all(teachers)
session.commit()
print(f"Teachers created")


# Генерація предметів
subjects_names = [
    "Математика", "Фізика", "Хімія", "Біологія", "Програмування",
    "Історія", "Філософія", "Англійська", "Економіка", "Соціологія"
]
subjects = []
for subject_name in sample(subjects_names, NUM_SUBJECTS):
    teacher = choice(teachers)
    subjects.append(Subject(name=subject_name, teacher=teacher))
session.add_all(subjects)
session.commit()
print(f"Subjects created")


# Генерація студентів
students = []
for _ in range(NUM_STUDENTS):
    name = fake.name()
    group = choice(groups)
    students.append(Student(name=name, group=group))
session.add_all(students)
session.commit()
print(f"Students created")


# Генерація оцінок
grades = []
for student in students:
    for _ in range(randint(MIN_GRADES, MAX_GRADES)):
        subject = choice(subjects)
        grade_value = randint(50, 100)
        grade_date = date(2025, randint(1, 10), randint(1, 28))
        grades.append(
            Grade(student=student, subject=subject, grade=grade_value, date_received=grade_date)
        )

session.add_all(grades)
session.commit()
print(f"Grades created")


# --- Завершуємо ---
session.close()
print("DataBase seeding completed")
