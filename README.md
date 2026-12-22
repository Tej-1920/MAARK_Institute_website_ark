<div align="center">

<table><tr><td align="left">
<pre>
  ███╗   ███╗ █████╗  █████╗ ██████╗ ██╗  ██╗
  ████╗ ████║██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝
  ██╔████╔██║███████║███████║██████╔╝█████╔╝ 
  ██║╚██╔╝██║██╔══██║██╔══██║██╔══██╗██╔═██╗ 
  ██║ ╚═╝ ██║██║  ██║██║  ██║██║  ██║██║  ██╗
  ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
           INSTITUTE DEFENCE ACADEMY
</pre>
</td></tr></table>`

**Athletics & Defence Fitness Academy — Web Portal & Admin Dashboard**

![Django](https://img.shields.io/badge/Django-5.0.1-556B2F?style=flat-square&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3A4F1F?style=flat-square&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Ready-6B8E23?style=flat-square&logo=postgresql&logoColor=white)
![WhiteNoise](https://img.shields.io/badge/WhiteNoise-Enabled-F5F5DC?style=flat-square&logoColor=556B2F)
![Cloudinary](https://img.shields.io/badge/Cloudinary-Media-3A4F1F?style=flat-square&logo=cloudinary&logoColor=white)
![Gunicorn](https://img.shields.io/badge/Gunicorn-WSGI-6B8E23?style=flat-square&logo=gunicorn&logoColor=white)

`Features  ·  Tech Stack  ·  Quick Start  ·  Deploy`

</div>

---

### ✨ Highlights

| | |
|---|---|
| **Public Showcase** | Events, Success Stories, Infrastructure, Job Board |
| **Batch-wise Stories** | Student achievements grouped by graduation year |
| **Events & Jobs** | Status-filtered events & external application links |
| **Role-Based Dashboards** | Admin (full CRUD + AJAX) / Student (read-only portal) |
| **Production-Ready** | WhiteNoise, HSTS, CSP, CSRF-safe, health endpoint |

---

### 🗂️ Project Peek

```text
MAARK-Institute/
├── apps/
│   └── core/               # Main app (models, views, forms, admin)
│       ├── models.py       # 6 models (UserProfile, Coach, Event, …)
│       ├── views.py        # 29 views (public, auth, admin, dashboard)
│       └── forms.py        # 7 forms with image validation
├── config/                 # Project configuration
│   ├── settings.py         # Env-driven, WhiteNoise, Cloudinary, security
│   ├── urls.py             # Root URLs + /health/ + error handlers
│   ├── wsgi.py
│   └── asgi.py
├── docs/
│   └── PROJECT_STATE.md    # Full project documentation
├── templates/              # 19 templates (base, pages, forms, 404/500)
├── static/                 # CSS, JS, images
├── build.sh                # CI build: install → collectstatic → migrate
└── Procfile                # gunicorn web process
```

---

### 🚀 Quick Start (Local)

```bash
# 1. Clone & enter
git clone <repo-url> && cd MAARK-Institute-website_ark

# 2. Virtual environment
python -m venv venv && source venv/bin/activate

# 3. Install deps
pip install -r requirements.txt

# 4. Environment
cp .env.example .env
# edit .env → set SECRET_KEY, DEBUG=True, ALLOWED_HOSTS=localhost,127.0.0.1

# 5. Database & run
python manage.py migrate
python manage.py runserver
```

Visit `http://localhost:8000` ✦

---

### ☁️ Deployment

**Heroku / Render / Railway / Fly.io ready:**
- `build.sh` — installs, collects static, runs migrations
- `Procfile` — `gunicorn config.wsgi:application`
- `/health/` — returns `{"status": "ok"}` for uptime checks

<details>
<summary><b>Environment Variables</b> (from <code>.env.example</code>)</summary>

| Variable | Required | Dev Default | Purpose |
|---|:---:|:---|---|
| `SECRET_KEY` | ✅ | `your-secret-key-here` | Django secret (generate: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`) |
| `DEBUG` | ✅ | `True` | `True` local / `False` production |
| `ALLOWED_HOSTS` | ✅ | `localhost,127.0.0.1` | Comma-separated hosts |
| `CSRF_TRUSTED_ORIGINS` | ✅ | `http://localhost:8000,http://127.0.0.1:8000` | CSRF-safe origins with scheme |
| `DATABASE_URL` | ⭕ | *(empty → SQLite)* | `postgres://user:pass@host:port/db` |
| `CLOUDINARY_URL` | ⭕ | *(empty → local media/)* | `cloudinary://key:secret@cloud_name` |
| `SECURE_SSL_REDIRECT` | ⭕ | `False` | `True` in production with SSL |
| `SERVE_MEDIA_LOCALLY` | ⭕ | `True` | `False` when using Cloudinary |
| `TIME_ZONE` | ⭕ | `Asia/Calcutta` | IANA timezone |

</details>

---

<div align="center">

**made with discipline & django ✦** `‧₊˚ (•̀ᴗ•́)و ̑̑`

</div>
