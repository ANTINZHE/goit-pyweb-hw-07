from sqlalchemy import func, desc
from database import SessionLocal
from models import Student, Group, Teacher, Subject, Grade

session = SessionLocal()

# Знайти 5 студентів із найбільшим середнім балом з усіх предметів
def select_1():
    result = (
        session.query(Student.name, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
        .join(Grade)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(5)
        .all()
    )
    return result


# Знайти студента із найвищим середнім балом з певного предмета
def select_2(subject_name):
    result = (
        session.query(Student.name, Subject.name, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
        .select_from(Student)
        .join(Grade)
        .join(Subject)
        .filter(Subject.name == subject_name)
        .group_by(Student.id, Subject.id)
        .order_by(desc("avg_grade"))
        .limit(1)
        .first()
    )
    return result


# Знайти середній бал у групах з певного предмета
def select_3(subject_name):
    result = (
        session.query(Group.name, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
        .select_from(Group)
        .join(Student)
        .join(Grade)
        .join(Subject)
        .filter(Subject.name == subject_name)
        .group_by(Group.id)
        .order_by(desc("avg_grade"))
        .all()
    )
    return result


# Знайти середній бал на потоці (по всій таблиці оцінок)
def select_4():
    result = session.query(func.round(func.avg(Grade.grade), 2).label("avg_grade")).scalar()
    return result


# Знайти які курси читає певний викладач
def select_5(teacher_name):
    result = (
        session.query(Subject.name)
        .join(Teacher)
        .filter(Teacher.name == teacher_name)
        .all()
    )
    return result


# Знайти список студентів у певній групі
def select_6(group_name):
    result = (
        session.query(Student.name)
        .join(Group)
        .filter(Group.name == group_name)
        .order_by(Student.name)
        .all()
    )
    return result


# Знайти оцінки студентів у окремій групі з певного предмета
def select_7(group_name, subject_name):
    result = (
        session.query(Student.name, Grade.grade)
        .select_from(Student)
        .join(Group, Group.id == Student.group_id)
        .join(Grade, Grade.student_id == Student.id)
        .join(Subject, Subject.id == Grade.subject_id)
        .filter(Group.name == group_name, Subject.name == subject_name)
        .order_by(Student.name)
        .all()
    )
    return result



# Знайти середній бал, який ставить певний викладач зі своїх предметів
def select_8(teacher_name):
    result = (
        session.query(Teacher.name, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
        .select_from(Teacher)
        .join(Subject)
        .join(Grade)
        .filter(Teacher.name == teacher_name)
        .group_by(Teacher.id)
        .first()
    )
    return result


# Знайти список курсів, які відвідує певний студент
def select_9(student_name):
    result = (
        session.query(Subject.name)
        .join(Grade)
        .join(Student)
        .filter(Student.name == student_name)
        .distinct()
        .all()
    )
    return result


# Список курсів, які певному студенту читає певний викладач
def select_10(student_name, teacher_name):
    result = (
        session.query(Subject.name)
        .select_from(Subject)
        .join(Teacher, Teacher.id == Subject.teacher_id)
        .join(Grade, Grade.subject_id == Subject.id)
        .join(Student, Student.id == Grade.student_id)
        .filter(Student.name == student_name, Teacher.name == teacher_name)
        .distinct()
        .all()
    )
    return result



if __name__ == "__main__":
    print("Топ 5 студентів за середнім балом:")
    for r in select_1():
        print(r)

    print("\nНайкращий студент з предмета:")
    print(select_2("Фізика"))

    print("\nСередній бал у групах з предмета:")
    for r in select_3("Фізика"):
        print(r)

    print("\nСередній бал на потоці:")
    print(select_4())

    print("\nКурси викладача:")
    print(select_5("Альберт Бабариченко"))

    print("\nСтуденти групи:")
    print(select_6("PK-11"))

    print("\nОцінки студентів групи з предмету:")
    print(select_7("PK-11", "Фізика"))

    print("\nСередній бал викладача:")
    print(select_8("Альберт Бабариченко"))

    print("\nКурси, які відвідує студент:")
    print(select_9("Василь Гресь"))

    print("\nКурси, які певному студенту читає певний викладач:")
    print(select_10("Василь Гресь", "Емілія Медведенко"))
