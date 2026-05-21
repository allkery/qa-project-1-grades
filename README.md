# Система учёта оценок студентов

Учебный проект — моя первая практика QA-автоматизации.

## Что я делал
Разработчик написал модуль grades.py, моя задача —
покрыть его тестами. Написал 26 тестов для классов
Student и Gradebook.

## Чему научился
- Писать тесты с pytest
- Проверять исключения через pytest.raises
- Использовать fixtures для общих данных
- Генерировать HTML-отчёты

## Запуск
```bash
pip install -r requirements.txt
pytest tests/ -v --html=report.html --self-contained-html
```