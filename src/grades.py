"""
Система учёта оценок студентов.
Модуль разработан командой backend. Передан в QA для тестирования.
"""


class Student:
    def __init__(self, name: str, student_id: str):
        if not name or not name.strip():
            raise ValueError("Имя студента не может быть пустым")
        if not student_id or not student_id.strip():
            raise ValueError("ID студента не может быть пустым")

        self.name = name.strip()
        self.student_id = student_id.strip()
        self.grades: dict[str, list[int]] = {}

    def add_grade(self, subject: str, grade: int):
        """Добавить оценку по предмету. Оценка от 1 до 5."""
        if not subject or not subject.strip():
            raise ValueError("Название предмета не может быть пустым")
        if not isinstance(grade, int) or grade < 1 or grade > 5:
            raise ValueError("Оценка должна быть целым числом от 1 до 5")

        subject = subject.strip()
        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)

    def get_average(self, subject: str = None) -> float:
        """
        Вернуть средний балл.
        Если subject указан — средний по предмету.
        Если нет — общий средний балл по всем предметам.
        """
        if subject:
            subject = subject.strip()
            if subject not in self.grades:
                raise ValueError(f"Предмет '{subject}' не найден")
            grades = self.grades[subject]
        else:
            if not self.grades:
                raise ValueError("У студента нет оценок")
            grades = [g for subject_grades in self.grades.values() for g in subject_grades]

        return round(sum(grades) / len(grades), 2)

    def get_subjects(self) -> list[str]:
        """Вернуть список предметов студента."""
        return list(self.grades.keys())

    def get_status(self) -> str:
        """
        Вернуть статус студента на основе среднего балла:
        5.0       — Отличник
        4.0–4.9   — Хорошист
        3.0–3.9   — Троечник
        ниже 3.0  — Должник
        """
        avg = self.get_average()
        if avg >= 5.0:
            return "Отличник"
        elif avg >= 4.0:
            return "Хорошист"
        elif avg >= 3.0:
            return "Троечник"
        else:
            return "Должник"


class Gradebook:
    def __init__(self):
        self.students: dict[str, Student] = {}

    def add_student(self, student: Student):
        """Добавить студента в журнал."""
        if student.student_id in self.students:
            raise ValueError(f"Студент с ID '{student.student_id}' уже существует")
        self.students[student.student_id] = student

    def get_student(self, student_id: str) -> Student:
        """Получить студента по ID."""
        if student_id not in self.students:
            raise ValueError(f"Студент с ID '{student_id}' не найден")
        return self.students[student_id]

    def remove_student(self, student_id: str):
        """Удалить студента из журнала."""
        if student_id not in self.students:
            raise ValueError(f"Студент с ID '{student_id}' не найден")
        del self.students[student_id]

    def get_top_students(self, n: int = 3) -> list[Student]:
        """Вернуть топ-N студентов по среднему баллу."""
        students_with_grades = [s for s in self.students.values() if s.grades]
        sorted_students = sorted(students_with_grades, key=lambda s: s.get_average(), reverse=True)
        return sorted_students[:n]

    def get_class_average(self) -> float:
        """Вернуть средний балл по всему классу."""
        students_with_grades = [s for s in self.students.values() if s.grades]
        if not students_with_grades:
            raise ValueError("В журнале нет студентов с оценками")
        averages = [s.get_average() for s in students_with_grades]
        return round(sum(averages) / len(averages), 2)

    def get_students_count(self) -> int:
        """Вернуть количество студентов в журнале."""
        return len(self.students)