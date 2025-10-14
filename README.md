 💌 Mailing Service (Курсовая работа Skypro)

Проект на Django для создания и управления email-рассылками.
Пользователь может регистрироваться, добавлять клиентов, создавать сообщения, запускать рассылки и смотреть статистику с кэшированием.

🚀 Основные возможности

🔐 Регистрация и вход по email

👥 Управление клиентами (CRUD)

💬 Создание и редактирование сообщений

🕓 Планирование и запуск рассылок

📊 Просмотр статистики отправок (с кэшированием)

🧑‍💼 Группа «Менеджеры» с особыми правами

⚙️ Админ-панель Django

🧾 Права доступа — пользователи видят только свои объекты

⚙️ Установка и запуск проекта
1️⃣ Клонировать проект
git clone https://github.com/Ilonahg/course_work4.git
cd course_work4

2️⃣ Установить зависимости
pip install -r requirements.txt

3️⃣ Создать и заполнить .env (по примеру .env.example)
cp .env.example .env

4️⃣ Применить миграции
python manage.py migrate

5️⃣ Создать суперпользователя
python manage.py createsuperuser

6️⃣ Запустить сервер разработки
python manage.py runserver

7️⃣ Открыть сайт

👉 http://127.0.0.1:8000/

🧩 Технологии

Python 3.11

Django 5.0+

PostgreSQL

HTML + базовый CSS

Flake8 (линтинг кода)

🗂️ Структура проекта
config/              # Основные настройки Django
mailing/             # Приложение для рассылок
users/               # Приложение пользователей
templates/           # HTML-шаблоны
requirements.txt     # Список зависимостей
manage.py            # Основной скрипт Django
README.md            # Документация проекта
.env.example         # Пример файла окружения

⚙️ Настройки окружения (.env.example)
# Основные настройки
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# Настройки базы данных (PostgreSQL)
DB_NAME=mailing_db
DB_USER=postgres
DB_PASSWORD=12345
DB_HOST=localhost
DB_PORT=5432

# Настройки почты (пример для Gmail)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_password
EMAIL_USE_TLS=True

👨‍💻 Автор

Гогильчин Илона
Курс Skypro · 2025
📧 django20055@gmail.com

Для создания группы “Менеджеры” и назначения прав используйте команду:
python manage.py create_managers_group!

🧠 Кэширование

В проекте реализовано серверное кэширование для страницы со статистикой рассылок.

Статистика (/mailing/statistics/) кэшируется на 5 минут (300 секунд).

Реализовано с помощью Django Cache API (cache.get() / cache.set()).

Это снижает нагрузку на базу данных при частом обновлении страницы.