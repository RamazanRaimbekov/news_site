# BindUz — News Portal (Django)

**BindUz** is a news portal built with Django. It includes a multi-page magazine website, a Jazzmin admin panel, a REST API, user authentication, a commenting system, advertisement banner management, and an integrated Telegram bot.

## Features

- **News Portal:** Multiple homepage layouts (`index` – `index-12`), article detail pages (`blog-details-1`, `blog-details-2`), archive, author, and about pages.
- **Authentication & Profile:** Registration (`/register/`), login (`/login/`), logout (`/logout/`), and profile updates (`/profile/`).
- **Comments & Contact:** Article comments (`Comment`), contact form (`Contact`), and newsletter subscription (`Subscribe`).
- **Advertisement Management (`Adv`):** Add, toggle, and position banners (`index_1`, `index_4`) directly from the admin panel.
- **Admin Panel:** Enhanced dashboard powered by `django-jazzmin` (`/admin/`).
- **REST API (DRF):** JSON API endpoints for news articles, comments, and active ads.
- **Telegram Bot:** Async `python-telegram-bot` management command (`/start`, `/news`, `/news4`) to deliver news directly in Telegram.

## Tech Stack

- **Backend:** Python, Django 6.1.4
- **API:** Django REST Framework 3.18.3
- **Admin UI:** django-jazzmin 3.0.5
- **Bot:** python-telegram-bot 22.8 (async)
- **Database:** SQLite
- **Media:** Pillow 13.0.0
- **Configuration:** python-dotenv

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/RamazanRaimbekov/news_site.git](https://github.com/RamazanRaimbekov/news_site.git)
   cd news_site
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # Linux / macOS:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file** next to `manage.py`:
   ```env
   BOT_TOKEN=your_telegram_bot_token
   EMAIL_HOST_PASSWORD=your_gmail_app_password
   ```

5. **Run migrations and create a superuser:**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Start the development server:**
   ```bash
   python manage.py runserver
   ```
   Site: `http://127.0.0.1:8000/`  
   Admin panel: `http://127.0.0.1:8000/admin/`

7. **Run the Telegram bot** (in a separate terminal):
   ```bash
   python manage.py bot
   ```

## REST API Endpoints

| Endpoint | Methods | Description |
| :--- | :--- | :--- |
| `/api/blogs/` | `GET` | List of news articles |
| `/api/comments/` | `GET`, `POST` | List comments or submit a new comment |
| `/api/adv/` | `GET` | List of active advertisement banners |

## Author

- **Raimbekov Ramazan** — [GitHub](https://github.com/RamazanRaimbekov)
