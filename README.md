
# 💌 Mailing Service (Курсовая Skypro)

Проект на Django для создания и управления email-рассылками.  
Пользователь может регистрироваться, добавлять клиентов, создавать сообщения и рассылки, запускать их и смотреть статистику.

---

## 🚀 Основные возможности

- Регистрация и вход по email  
- CRUD для клиентов, сообщений и рассылок  
- Запуск рассылки из интерфейса  
- Просмотр статистики отправок  
- Админ-панель  
- Проверка прав доступа (только свои объекты)  

---

## ⚙️ Установка и запуск

1. Клонировать проект:
   ```bash
   git clone https://github.com/Ilonahg/course_work4.git
   


Установить зависимости:

pip install -r requirements.txt


Создать и заполнить .env по примеру:

cp .env.example .env


Применить миграции:

python manage.py migrate


Создать суперпользователя:

python manage.py createsuperuser


Запустить сервер:

python manage.py runserver


Открыть сайт:

http://127.0.0.1:8000/

🧩 Технологии

Python 3.11

Django 5.2

SQLite

HTML, CSS (базовые шаблоны)

Flake8

📁 Структура проекта
config/         # Настройки проекта
mailing/        # Приложение рассылок
users/          # Приложение пользователей
templates/      # HTML-шаблоны
manage.py
requirements.txt
README.md
.gitignore
.env.example

👨‍💻 Автор

Гогильчин Илона
Курс Skypro · 2025


---

## 📄 2. **.env.example**
```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_password
EMAIL_USE_TLS=True