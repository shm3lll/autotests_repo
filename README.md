# Автотесты по дисциплине «Тестирование программного обеспечения»

![Run autotests](https://github.com/<ваш-логин>/<имя-репозитория>/actions/workflows/run-tests.yml/badge.svg)

Тесты из лабораторных работ, запускаемые автоматически в GitHub Actions при каждом push.

| Папка | Лабораторная | Что тестируется | Инструменты |
|-------|--------------|-----------------|-------------|
| `lab3_selenium` | ЛР 3 | Страница логина | Selenium, pytest |
| `lab4_page_object` | ЛР 4 | Контактная форма (Page Object) | Selenium, pytest |
| `lab5_api` | ЛР 5 | REST API JSONPlaceholder | requests, pytest, Postman |
| `lab6_unittest` | ЛР 6 | Класс Calculator | unittest (запуск через pytest) |

## Локальный запуск

```
pip install -r requirements.txt
python -m pytest lab6_unittest -v
python -m pytest lab5_api -v
python -m pytest lab3_selenium -v
python -m pytest lab4_page_object -v
```

Для UI-тестов нужен Google Chrome. Чтобы запустить их без окна браузера, задайте переменную `HEADLESS=1`.
