# 🚀 FastAPI Project - Контрольная работа №2

Данный проект представляет собой реализацию контрольной работы №2 на базе фреймворка **FastAPI**. В нем реализованы механизмы валидации данных, поиск по каталогу, аутентификация через подписанные cookies и работа с HTTP-заголовками.

---

## 📂 Структура проекта
*   `main.py` — Точка входа в приложение, содержит все API-эндпоинты.
*   `models.py` — Описание Pydantic-моделей для строгой валидации входящих данных.
*   `test_solution.py` — Скрипт для автоматизированного тестирования всех функций API.
*   `requirements.txt` — Список необходимых Python-библиотек.

---

## 🛠 Установка и запуск

### 1. Подготовка окружения
Рекомендуется использовать Python 3.10+.

```bash
# Создание виртуального окружения
python -m venv venv

# Активация (Windows)
venv\Scripts\activate

# Активация (Linux/macOS)
source venv/bin/activate
```

### 2. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 3. Запуск сервера
```bash
uvicorn main:app --reload
```
После запуска API будет доступно по адресу: `http://127.0.0.1:8000`

---

## 📖 Обзор API (Эндпоинты)

### 👤 Пользователи
*   `POST /create_user` — Создание пользователя с валидацией email и возраста.

### 🛒 Продукты
*   `GET /product/{product_id}` — Получение информации о товаре по его ID.
*   `GET /products/search?keyword=...` — Поиск товаров по ключевому слову и категории.

### 🔐 Аутентификация (Cookies)
Реализован механизм сессий с использованием криптографически подписанных кук (`itsdangerous`).
*   `POST /login` — Вход в систему (логин: `user123`, пароль: `password123`). Устанавливает `session_token`.
*   `GET /profile` — Доступ к защищенному профилю. Сессия автоматически обновляется или истекает через 5 минут.

### 📨 Заголовки (Headers)
*   `GET /headers` — Извлечение и валидация заголовков `User-Agent` и `Accept-Language`.
*   `GET /info` — Демонстрация работы с заголовками ответа (`X-Server-Time`).

---

## ✅ Тестирование
Для проверки работоспособности всех функций запустите тестовый скрипт при **включенном** сервере:
```bash
python test_solution.py
```

---

## 💻 Технологии
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
