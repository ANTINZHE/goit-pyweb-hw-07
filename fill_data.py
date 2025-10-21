from datetime import datetime
import faker
import random
from random import randint
import sqlite3

NUMBER_STUDENTS = 40
NUMBER_GROUPS = 3
NUMBER_SUBJECTS = 5
NUMBER_TEACHERS = 3
NUMBER_RATINGS = 10
subjects_list = [
    "Математика", "Фізика", "Хімія", "Біологія", "Програмування",
    "Історія", "Філософія", "Англійська мова", "Економіка", "Соціологія",
    "Інформатика", "Механіка", "Психологія", "Алгоритми", "Правознавство"
]


def generate_fake_data(number_students, number_teachers, number_groups, number_subjects) -> tuple():
    fake_students = []  # тут зберігатимемо студентів
    fake_teachers = [] #  тут зберігатимемо викладачів
    fake_groups = []  # тут зберігатимемо групи

    fake_data = faker.Faker()

    # Згенеруємо number_students кількість студентів'''
    for _ in range(number_students):
        fake_students.append(fake_data.name())

    # Згенеруємо number_teachers кількість викладачів'''
    for _ in range(number_teachers):
        fake_teachers.append(fake_data.name())

    # Та number_groups набір груп
    for i in range(number_groups):
        fake_groups.append(f"PK-{i + 11}")

    fake_subjects = random.sample(subjects_list, number_subjects)

    return fake_students, fake_teachers, fake_groups, fake_subjects


def prepare_data(students, teachers, groups, subjects) -> tuple():
    for_students = []
    # готуємо список кортежів студентів
    for student in students:
        for_students.append((student, randint(1, NUMBER_GROUPS)))

    for_teachers = []
    # готуємо список кортежів вчителів
    for teacher in teachers:
        for_teachers.append((teacher,))

    for_groups = []
    # готуємо список кортежів груп
    for group in groups:
        for_groups.append((group, ))

    for_subjects = []
    # готуємо список кортежів предметів
    for subject in subjects:
        for_subjects.append((subject, randint(1, NUMBER_TEACHERS)))

    for_ratings = []

    for _ in range(NUMBER_RATINGS * NUMBER_STUDENTS):
        for_ratings.append((
            randint(1, NUMBER_STUDENTS),
            randint(1, NUMBER_SUBJECTS),
            randint(1, 100),
            datetime(2025, 10, randint(1, 28)).date()
        ))

    return for_students, for_teachers, for_groups, for_subjects, for_ratings


def insert_data_to_db(students, teachers, groups, subjects, ratings) -> None:
    # Створимо з'єднання з нашою БД та отримаємо об'єкт курсору для маніпуляцій з даними

    with sqlite3.connect('salary.db') as con:

        cur = con.cursor()

        # Очищаємо таблиці перед вставленням нових даних
        cur.execute("DELETE FROM rating")
        cur.execute("DELETE FROM subjects")
        cur.execute("DELETE FROM teachers")
        cur.execute("DELETE FROM students")
        cur.execute("DELETE FROM groups")
        # Скидаємо лічильники AUTOINCREMENT
        cur.execute("DELETE FROM sqlite_sequence;")

        '''Заповнюємо таблицю компаній. І створюємо скрипт для вставлення, де змінні, які вставлятимемо, відзначимо
        знаком заповнювача (?) '''

        sql_to_group = """INSERT INTO groups(group_name)
                               VALUES (?)"""

        cur.executemany(sql_to_group, groups)

        sql_to_students = """INSERT INTO students(student, group_id)
                               VALUES (?, ?)"""

        cur.executemany(sql_to_students, students)

        sql_to_teachers = """INSERT INTO teachers(teacher)
                                       VALUES (?)"""

        cur.executemany(sql_to_teachers, teachers)

        sql_to_subjects = """INSERT INTO subjects(subject_name, teacher_id)
                                               VALUES (?, ?)"""

        cur.executemany(sql_to_subjects, subjects)

        sql_to_ratings = """INSERT INTO rating(student_id, subject_id, rate, date_of)
                                                       VALUES (?, ?, ?, ?)"""

        cur.executemany(sql_to_ratings, ratings)

        # Фіксуємо наші зміни в БД

        con.commit()


if __name__ == "__main__":
    students, teachers, groups, subjects, ratings = prepare_data(*generate_fake_data(NUMBER_STUDENTS, NUMBER_TEACHERS, NUMBER_GROUPS, NUMBER_SUBJECTS))
    insert_data_to_db(students, teachers, groups, subjects, ratings)
