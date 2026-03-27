# 🏥 HealthCare Pro — Final Year BCA Project
### A Complete Health & Wellness Management System built with Python Flask

---

## 📋 FEATURES

| Feature | Description |
|---|---|
| 🔐 Login / Register | Secure user authentication with sessions |
| 📊 Dashboard | Real-time health overview with vitals cards |
| ❤️ Vitals Monitor | Heart Rate, Blood Pressure, Temperature, Sugar, O₂ |
| 📅 Appointments | Book, view, complete, cancel doctor appointments |
| 💊 Prescriptions | Add and manage medication prescriptions |
| 📈 Reports & Analytics | Chart.js trend graphs for all vitals |
| 🤖 AI MedBot | Intelligent health Q&A chatbot |
| 👤 Profile | User profile management |

---

## 🚀 HOW TO RUN (Step-by-Step)

### Step 1 — Make sure Python is installed
```
python --version   # Should be 3.8 or higher
```

### Step 2 — Open the project folder in VS Code
```
File → Open Folder → select the "healthapp" folder
```

### Step 3 — Open the terminal in VS Code
```
Terminal → New Terminal (Ctrl + `)
```

### Step 4 — Install Flask
```bash
pip install flask
```

### Step 5 — Run the app
```bash
python app.py
```

### Step 6 — Open in browser
```
http://127.0.0.1:5000
```

---

## 🔑 DEMO LOGIN CREDENTIALS

| Role | Username | Password |
|---|---|---|
| Admin | admin | admin123 |
| Patient | patient | patient123 |

Or click the demo buttons on the login page!

---

## 📁 PROJECT STRUCTURE

```
healthapp/
│
├── app.py                  ← Main Flask application (routes + logic)
├── requirements.txt        ← Python dependencies
├── README.md               ← This file
│
└── templates/
    ├── base.html           ← Base layout with sidebar
    ├── login.html          ← Login page
    ├── register.html       ← Registration page
    ├── dashboard.html      ← Main dashboard
    ├── vitals.html         ← Vitals monitoring & logging
    ├── appointments.html   ← Appointment booking
    ├── prescriptions.html  ← Prescription management
    ├── reports.html        ← Analytics with charts
    ├── chatbot.html        ← AI chatbot interface
    └── profile.html        ← User profile
```

---

## 🌐 HOW TO DEPLOY (For Production)

### Option 1 — Deploy on Render (Free)
1. Create account at https://render.com
2. New → Web Service → Connect GitHub repo
3. Build Command: `pip install flask`
4. Start Command: `gunicorn app:app`

### Option 2 — Deploy on PythonAnywhere (Free)
1. Create account at https://www.pythonanywhere.com
2. Upload files, set WSGI to point to app.py
3. Install flask in the bash console

---

## 💡 TECH STACK

- **Backend**: Python 3 + Flask
- **Frontend**: HTML5, CSS3, Vanilla JS
- **Charts**: Chart.js (CDN)
- **Icons**: Font Awesome 6 (CDN)
- **Fonts**: Google Fonts (Plus Jakarta Sans)
- **Database**: In-memory (can be upgraded to SQLite/PostgreSQL)

---

## 🎓 FOR BCA PROJECT SUBMISSION

This project demonstrates:
- Full-stack web development with Python Flask
- RESTful API design
- Session-based authentication
- Responsive UI/UX design
- Real-time health monitoring
- Data visualization with charts
- AI chatbot integration
- Medical domain knowledge

---

## 📞 SUPPORT

For any issues, check:
1. Python version ≥ 3.8
2. Flask installed (`pip install flask`)
3. Running from inside the `healthapp/` folder
4. Port 5000 not in use by another app

---
*Made with ❤️ for BCA Final Year Project*
