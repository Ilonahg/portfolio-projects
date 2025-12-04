🕒 Habit Tracker API

Habit Tracker is a Django REST API service for managing habits and their reminders.
The project was created as part of a coursework assignment and demonstrates:

working with DRF (Django REST Framework),

Celery for scheduled tasks,

integration with a Telegram bot,

data validation,

pagination, permissions, and code testing.

🚀 Core Functionality

User registration and authentication

Creating, editing, and deleting habits

Ability to share habits (public habits)

A separate field for “pleasant habits”

Execution periodicity (daily, weekly, etc.)

Telegram notifications about habits

Pagination of habit lists

Execution time limit (no more than 120 seconds)

Delayed tasks via Celery + Redis

🧩 Project Technologies
Category	Technologies Used
Project Core	Python 3.12, Django 5, Django REST Framework
Asynchronous Tasks	Celery + Redis
Database	SQLite by default, PostgreSQL available
Authorization	JWT tokens via SimpleJWT
Validation & Permissions	DRF Permissions, custom validators
Testing	unittest, pytest, coverage
Telegram	python-telegram-bot
CORS	django-cors-headers
Containerization	Docker support (optional)
⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/Ilonahg/portfolio-projects
cd habit_tracker

2️⃣ Create a virtual environment
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Configure environment variables (.env)

Create a .env file in the project root and add:

DEBUG=True
SECRET_KEY=django_secret_key
ALLOWED_HOSTS=127.0.0.1,localhost
TELEGRAM_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_telegram_id
CELERY_BROKER_URL=redis://localhost:6379/0

📡 Server Launch
Start Django
python manage.py runserver

Start Celery (in another terminal)
celery -A config worker -l info

Start Redis (if not already running)
redis-server

🔗 Main API Endpoints
👤 Users
Method	URL	Description
POST	/api/users/register/	User registration
POST	/api/users/login/	Authentication (JWT)
GET	/api/users/profile/	View profile
✅ Habits
Method	URL	Description
GET	/api/habits/	Habit list
POST	/api/habits/	Create a new habit
GET	/api/habits/{id}/	View a habit
PATCH	/api/habits/{id}/	Update a habit
DELETE	/api/habits/{id}/	Delete a habit
🔒 Permissions

A user can see only their own habits and public habits of others.
Deletion and editing are allowed only for one’s own habits.

Validators ensure:

execution time ≤ 120 seconds,

at least one of the fields is provided: reward or related_habit,

“pleasant habits” cannot have a reward.

⏰ Celery Tasks

Celery is used for automatic habit reminder notifications.
Each habit with a specified time creates a scheduled task that sends a Telegram reminder.

🧪 Testing

All main components are covered with tests:

habit creation, updating, and deletion,

user authentication,

endpoint and validator checks.

Run tests:

python manage.py test


Code coverage:

coverage run --source='.' manage.py test
coverage report


📊 Overall coverage: 80%, meeting course requirements.

🧼 Code Quality

The code complies with PEP8 and was checked with flake8:

flake8 . --exclude=migrations


✅ Result — 100% error free.

📁 Project Structure
habit_tracker/
│
├── config/                # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── celery.py
│
├── users/                 # Users app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── tests.py
│
├── habits/                # Habits app
│   ├── models.py
│   ├── views.py
│   ├── validators.py
│   ├── tasks.py
│   ├── tests.py
│
├── requirements.txt
├── manage.py
└── README.md

🧠 Author & Contacts

Author: Ilona Hohilchyn
Project: Course Work — “Habit Tracker”
GitHub: https://github.com/Ilonahg/portfolio-projects

🏁 Conclusion

The project successfully implements the requirements of the coursework:

REST API with CRUD operations

Telegram integration

Celery tasks

JWT authentication

≥80% test coverage

Clean, PEP8-compliant code

✅ Ready for demonstration and defense!