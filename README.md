# UI автотесты — demoqa.com

Учебный проект — попробовал написать автотесты на Playwright + pytest.
Выбрал demoqa.com потому что там удобные элементы для практики.

## Запуск

```bash
pip install -r requirements.txt
playwright install chromium
pytest tests/ -v
```

## Что покрыто

- Practice Form: заполнение всех полей, валидация обязательных
- Alerts: JS alert, confirm box, prompt с вводом текста
- Date Picker: выбор даты через поле ввода

## Структура

```
├── conftest.py       — фикстура для browser/page
├── requirements.txt
└── tests/
    ├── test_form.py
    ├── test_alerts.py
    └── test_datepicker.py
```

## Заметки

Пока без Page Object Model — планирую переписать когда разберусь лучше.
Тесты гоняю с headless=False чтобы видеть что происходит.

Главный урок из этого проекта: on("dialog") надо вешать ДО клика на кнопку,
иначе playwright не успевает перехватить alert. Потерял на этом час.
