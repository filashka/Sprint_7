# Sprint 7 — Тестирование API Яндекс Самокат

Автотесты для API учебного сервиса [Яндекс Самокат](https://qa-scooter.praktikum-services.ru/docs/).

## Структура проекта

```
Sprint_7/
├── conftest.py              # Фикстуры pytest
├── helpers.py               # Вспомогательные функции
├── urls.py                  # URL эндпоинтов
├── data.py                  # Тестовые данные
├── requirements.txt         # Зависимости
├── pytest.ini               # Конфигурация pytest
└── tests/
    ├── test_create_courier.py   # Создание курьера
    ├── test_login_courier.py    # Логин курьера
    ├── test_create_order.py     # Создание заказа
    ├── test_order_list.py       # Список заказов
    ├── test_delete_courier.py   # Удаление курьера
    ├── test_accept_order.py     # Принятие заказа
    └── test_get_order.py        # Получение заказа по номеру
```

## Тестируемые ручки

| Ручка | Метод | Эндпоинт | Тестов |
|-------|-------|----------|--------|
| Создание курьера | `POST` | `/api/v1/courier` | 5 |
| Логин курьера | `POST` | `/api/v1/courier/login` | 6 |
| Создание заказа | `POST` | `/api/v1/orders` | 4 |
| Список заказов | `GET` | `/api/v1/orders` | 1 |
| Удаление курьера | `DELETE` | `/api/v1/courier/:id` | 3 |
| Принятие заказа | `PUT` | `/api/v1/orders/accept/:id` | 5 |
| Получение заказа | `GET` | `/api/v1/orders/track` | 3 |

## Запуск

### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Запуск тестов

```bash
pytest
```

### Allure-отчёт

```bash
# Генерация и просмотр
allure serve target/allure-results
```
