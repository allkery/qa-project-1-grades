import pytest
from src.grades import Student, Gradebook

@pytest.fixture
def student():
    return Student("Alex", "1")

@pytest.fixture
def gradebook():
    return Gradebook()


def test_create_student_with_valid_name_and_ID(student):
    """Студент создаётся с правильным именем и ID"""
    assert student.name == "Alex"
    assert student.student_id == "1"
    

def test_create_student_empty_name_raises_error():
    """Нельзя создать студента с пустым именем"""
    with pytest.raises(ValueError):
        Student('', '1')


def test_create_student_empty_id_raises_error():
    """Нельзя создать студента с пустым ID"""
    with pytest.raises(ValueError):
        Student('Bob', '')


def test_add_grade_successfully(student):
    """Оценка добавляется корректно"""
    student.add_grade("PE", 5)

    assert student.grades['PE'][0] == 5


def test_add_grade_less_than_one_raises_error(student):
    """Нельзя добавить оценку меньше 1"""
    with pytest.raises(ValueError):
        student.add_grade("Math", -2)


def test_add_grade_greater_than_five_raises_error(student):
    """Нельзя добавить оценку больше 5"""
    with pytest.raises(ValueError):
        student.add_grade("Music", 10)


def test_add_grade_zero_raises_error(student):
    """Нельзя добавить оценку равную 0"""
    with pytest.raises(ValueError):
        student.add_grade("Physics", 0)


def test_get_subject_average_is_correct(student):
    """Средний балл по предмету считается правильно"""
    student.add_grade('Geography', 4)
    student.add_grade('Geography', 5)
    student.add_grade('Geography', 3)

    assert student.get_average('Geography') == 4.0


def test_get_total_average_all_subjects_is_correct(student):
    """Общий средний балл считается по всем предметам"""
    student.add_grade('Geography', 4)
    student.add_grade("Physics", 5)
    student.add_grade("Chemistry", 3)

    assert student.get_average() == 4.0


def test_get_average_nonexistent_subject_raises_error(student):
    """Ошибка если запросить средний по несуществующему предмету"""
    with pytest.raises(ValueError):
        student.get_average('Algebra')


def test_get_average_no_grades_raises_error(student):
    """Ошибка если у студента вообще нет оценок"""
    student.add_grade("Chemistry", 3)
    with pytest.raises(ValueError):
        student.get_average('Geometry')


def test_get_subject_returns_list_of_subjects(student):
    """get_subjects() возвращает список предметов"""
    student.add_grade('Geography', 4)
    student.add_grade("Physics", 5)
    student.add_grade("Chemistry", 3)

    assert student.get_subjects() == ['Geography', 'Physics', 'Chemistry']


def test_get_status_excellent_student_for_average_five(student):
    """Статус "Отличник" при среднем 5.0"""
    student.add_grade('Geography', 5)
    student.add_grade("Physics", 5)

    assert student.get_status() == 'Отличник'


def test_get_status_good_student_for_average_four_to_five(student):
    """Статус "Хорошист" при среднем 4.0–4.9"""
    student.add_grade('Geography', 4)
    student.add_grade("Physics", 5)

    assert student.get_status() == 'Хорошист'


def test_get_status_satisfactory_student_for_average_three_to_four(student):
    """Статус "Троечник" при среднем 3.0–3.9"""
    student.add_grade('Geography', 4)
    student.add_grade("Physics", 3)

    assert student.get_status() == 'Троечник'


def test_get_status_failing_student_for_average_below_three(student):
    """Статус "Должник" при среднем ниже 3.0"""
    student.add_grade('Geography', 2)
    student.add_grade("Physics", 3)

    assert student.get_status() == 'Должник'


def test_add_student_to_gradebook_successfully(gradebook, student):
    """Студент добавляется в журнал"""
    gradebook.add_student(student)

    assert gradebook.get_students_count() == 1


def test_add_student_duplicate_id_raises_error(gradebook, student):
    """Нельзя добавить студента с дублирующимся ID"""
    student_2 = Student('Bob', '1')
    gradebook.add_student(student)
    with pytest.raises(ValueError):
        gradebook.add_student(student_2)


def test_get_student_by_id_successfully(gradebook, student):
    """Можно получить студента по ID"""
    gradebook.add_student(student)

    assert gradebook.get_student('1').name == 'Alex'
    assert gradebook.get_student('1').student_id == '1'


def test_get_nonexistent_student_raises_error(gradebook):
    """Ошибка при получении несуществующего студента"""
    with pytest.raises(ValueError):
        gradebook.get_student('1')


def test_delete_student_from_gradebook_successfully(gradebook, student):
    """Студент удаляется из журнала"""
    gradebook.add_student(student)
    gradebook.remove_student('1')

    assert gradebook.get_students_count() == 0


def test_delete_nonexistent_student_raises_error(gradebook):
    """Ошибка при удалении несуществующего студента"""
    with pytest.raises(ValueError):
        gradebook.remove_student('1')


def test_get_top_students_returns_sorted_by_average(gradebook, student):
    """get_top_students() возвращает топ по среднему баллу	"""
    student_2 = Student('Bob', '2')
    student_3 = Student('Donald', '3')
    student.add_grade('PE', 5)
    student.add_grade('PE', 5)
    student_2 = Student('Bob', '2')
    student_2.add_grade('PE', 4)
    student_2.add_grade('PE', 4)
    student_3 = Student('Donald', '3')
    student_3.add_grade('PE', 5)
    student_3.add_grade('PE', 4)
    gradebook.add_student(student)
    gradebook.add_student(student_2)
    gradebook.add_student(student_3)

    assert gradebook.get_top_students()[0].name == 'Alex'
    assert gradebook.get_top_students()[1].name == 'Donald'
    assert gradebook.get_top_students()[2].name == 'Bob'


def test_get_class_average_is_correct(gradebook, student):
    """Средний балл по классу считается правильно"""
    student_2 = Student('Bob', '2')
    student_3 = Student('Donald', '3')
    student.add_grade('PE', 5)
    student_2.add_grade('PE', 4)
    student_3.add_grade('PE', 3)
    gradebook.add_student(student)
    gradebook.add_student(student_2)
    gradebook.add_student(student_3)

    assert gradebook.get_class_average() == 4.0


def test_get_class_average_no_students_with_grades_raies_error(gradebook):
    """Ошибка если в журнале нет студентов с оценками"""
    with pytest.raises(ValueError):
        gradebook.get_class_average()


def test_get_students_count_returns_correct_numbers(gradebook, student):
    """get_students_count() возвращает правильное число"""
    gradebook.add_student(student)
    assert gradebook.get_students_count() == 1