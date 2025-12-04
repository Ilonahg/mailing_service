 💌 Mailing Service (Skypro Course Project)

A Django-based project for creating and managing email newsletters.
Users can register, add clients, compose messages, schedule mailings, and view cached delivery statistics.

🚀 Key Features

🔐 Email-based registration and login
👥 Client management (CRUD)
💬 Message creation and editing
🕓 Scheduling and running mailings
📊 Delivery statistics with caching
🧑‍💼 “Managers” group with special permissions
⚙️ Django admin panel
🧾 Access control — users see only their own objects

⚙️ Installation & Setup

1️⃣ Clone the repository

git clone https://github.com/Ilonahg/my-portfolio-projects
cd course_work2


2️⃣ Install dependencies

pip install -r requirements.txt


3️⃣ Create and configure .env (based on .env.example)

cp .env.example .env


4️⃣ Apply migrations

python manage.py migrate


5️⃣ Create a superuser

python manage.py createsuperuser


6️⃣ Start the development server

python manage.py runserver


7️⃣ Open the website
👉 http://127.0.0.1:8000/

🧩 Technologies Used

Python 3.11

Django 5.0+

PostgreSQL

HTML + basic CSS

Flake8 (code linting)

🗂️ Project Structure
config/              # Django core settings
mailing/             # Mailing app
users/               # User management app
templates/           # HTML templates
requirements.txt     # Dependencies
manage.py            # Django management script
README.md            # Project documentation
.env.example         # Environment variables template

⚙️ Environment Configuration (.env.example)
# Core settings
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# PostgreSQL settings
DB_NAME=mailing_db
DB_USER=postgres
DB_PASSWORD=12345
DB_HOST=localhost
DB_PORT=5432

# Email settings (example: Gmail)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_password
EMAIL_USE_TLS=True

To create the “Managers” group and assign permissions, run:

python manage.py create_managers_group

🧠 Caching

The project uses server-side caching for the newsletter statistics page.

The statistics page (/mailing/statistics/) is cached for 5 minutes (300 seconds).

Implemented using Django’s Cache API (cache.get() / cache.set()).

This reduces database load when the page is refreshed frequently.

👨‍💻 Author

Ilona Hohilchyn
Skypro Course · 2025