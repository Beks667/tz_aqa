# AQA Python — Saucedemo Login Automation

Проект автоматизированного тестирования сценариев авторизации для сайта  
https://www.saucedemo.com/

## Технологии
- Python 3.10
- Playwright
- Pytest
- Allure
- Docker
- Page Object Model (POM)

## Реализованные тесты
- Успешный логин (standard_user / secret_sauce)
- Логин с неверным паролем
- Логин заблокированного пользователя (locked_out_user)
- Логин с пустыми полями
- Логин пользователем performance_glitch_user с проверкой корректного перехода на страницу

## Структура проекта
    saucedemo-aqa/
    ├── pages/ # Page Objects
    │ ├── login_page.py
    │ └── inventory_page.py
    ├── tests/ # Тесты и фикстуры
    │ ├── conftest.py
    │ └── test_login.py
    ├── Dockerfile
    ├── requirements.txt
    └── README.md


## Локальный запуск

### Установка зависимостей
```bash
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install
```

## Запуск тестов
    pytest --alluredir=allure-results

## Просмотр Allure-отчёта
    allure serve allure-results

## Запуск в Docker
### Сборка Docker-образа
    docker build -t saucedemo-aqa .

### Запуск тестов в контейнере
    docker run --rm saucedemo-aqa

