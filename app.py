from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from datetime import datetime
import json, random, os

app = Flask(__name__)
app.secret_key = "healthwellness_secret_2024"

# ---------- In-memory data store (replace with DB in production) ----------
users_db = {
    "admin": {"password": "admin123", "name": "Dr. Admin", "role": "admin"},
    "patient": {"password": "patient123", "name": "John Doe", "role": "patient"}
}

appointments_db = []
prescriptions_db = []
vitals_db = []
messages_db = []  # AI chat history per session

# ---------- Auth ----------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = users_db.get(username)
        if user and user["password"] == password:
            session["user"] = username
            session["name"] = user["name"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))
        return render_template("login.html", error="Invalid credentials")
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        name = request.form.get("name")
        if username in users_db:
            return render_template("register.html", error="Username already exists")
        users_db[username] = {"password": password, "name": name, "role": "patient"}
        session["user"] = username
        session["name"] = name
        session["role"] = "patient"
        return redirect(url_for("dashboard"))
    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ---------- Dashboard ----------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    user_vitals = [v for v in vitals_db if v["user"] == session["user"]]
    latest = user_vitals[-1] if user_vitals else None
    user_appointments = [a for a in appointments_db if a["user"] == session["user"]]
    upcoming = [a for a in user_appointments if a["status"] == "Scheduled"][:3]
    user_prescriptions = [p for p in prescriptions_db if p["user"] == session["user"]]
    return render_template("dashboard.html",
        latest=latest,
        upcoming=upcoming,
        prescriptions=user_prescriptions[:3],
        total_appointments=len(user_appointments),
        total_vitals=len(user_vitals),
        total_prescriptions=len(user_prescriptions)
    )

# ---------- Vitals ----------
@app.route("/vitals", methods=["GET", "POST"])
def vitals():
    if "user" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        record = {
            "id": len(vitals_db) + 1,
            "user": session["user"],
            "heart_rate": request.form.get("heart_rate"),
            "temperature": request.form.get("temperature"),
            "systolic": request.form.get("systolic"),
            "diastolic": request.form.get("diastolic"),
            "sugar_level": request.form.get("sugar_level"),
            "weight": request.form.get("weight"),
            "oxygen": request.form.get("oxygen"),
            "notes": request.form.get("notes", ""),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        vitals_db.append(record)
        return redirect(url_for("vitals"))
    user_vitals = [v for v in vitals_db if v["user"] == session["user"]]
    return render_template("vitals.html", vitals=user_vitals[::-1])

@app.route("/api/vitals_chart")
def vitals_chart():
    if "user" not in session:
        return jsonify({})
    user_vitals = [v for v in vitals_db if v["user"] == session["user"]][-10:]
    return jsonify({
        "labels": [v["timestamp"][-5:] for v in user_vitals],
        "heart_rate": [v["heart_rate"] for v in user_vitals],
        "sugar": [v["sugar_level"] for v in user_vitals],
        "systolic": [v["systolic"] for v in user_vitals],
        "temperature": [v["temperature"] for v in user_vitals],
    })

# ---------- Appointments ----------
@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    if "user" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        appt = {
            "id": len(appointments_db) + 1,
            "user": session["user"],
            "patient_name": session["name"],
            "doctor": request.form.get("doctor"),
            "department": request.form.get("department"),
            "date": request.form.get("date"),
            "time": request.form.get("time"),
            "reason": request.form.get("reason"),
            "status": "Scheduled",
            "created": datetime.now().strftime("%Y-%m-%d")
        }
        appointments_db.append(appt)
        return redirect(url_for("appointments"))
    user_appts = [a for a in appointments_db if a["user"] == session["user"]]
    return render_template("appointments.html", appointments=user_appts[::-1])

@app.route("/appointments/cancel/<int:appt_id>")
def cancel_appointment(appt_id):
    for a in appointments_db:
        if a["id"] == appt_id and a["user"] == session.get("user"):
            a["status"] = "Cancelled"
    return redirect(url_for("appointments"))

@app.route("/appointments/complete/<int:appt_id>")
def complete_appointment(appt_id):
    for a in appointments_db:
        if a["id"] == appt_id:
            a["status"] = "Completed"
    return redirect(url_for("appointments"))

# ---------- Prescriptions ----------
@app.route("/prescriptions", methods=["GET", "POST"])
def prescriptions():
    if "user" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        presc = {
            "id": len(prescriptions_db) + 1,
            "user": session["user"],
            "patient_name": session["name"],
            "doctor": request.form.get("doctor"),
            "medication": request.form.get("medication"),
            "dosage": request.form.get("dosage"),
            "frequency": request.form.get("frequency"),
            "duration": request.form.get("duration"),
            "instructions": request.form.get("instructions"),
            "date": datetime.now().strftime("%Y-%m-%d"),
            "status": "Active"
        }
        prescriptions_db.append(presc)
        return redirect(url_for("prescriptions"))
    user_presc = [p for p in prescriptions_db if p["user"] == session["user"]]
    return render_template("prescriptions.html", prescriptions=user_presc[::-1])

# ---------- AI Chatbot ----------
@app.route("/chatbot")
def chatbot():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("chatbot.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401
    data = request.get_json()
    user_message = data.get("message", "").lower()
    response = get_health_response(user_message)
    return jsonify({"response": response})

def get_health_response(msg):
    responses = {
        "heart rate": "A normal resting heart rate for adults is 60–100 bpm. Athletes may have rates as low as 40 bpm. If you notice persistent high or low rates, consult your doctor.",
        "blood pressure": "Normal BP is below 120/80 mmHg. 130-139/80-89 is Stage 1 hypertension. Above 140/90 is Stage 2. Always consult a physician for proper diagnosis.",
        "sugar": "Fasting blood sugar should be 70–99 mg/dL. 100–125 is prediabetes. 126+ indicates diabetes. Monitor regularly and maintain a balanced diet.",
        "glucose": "Fasting blood glucose: Normal < 100 mg/dL. Prediabetes: 100–125. Diabetes: ≥126 mg/dL (confirmed twice). Post-meal: < 140 mg/dL is ideal.",
        "temperature": "Normal body temperature is 97–99°F (36.1–37.2°C). A fever is generally 100.4°F (38°C) or higher. Seek care if above 103°F.",
        "bmi": "BMI = weight(kg) / height(m)². Under 18.5 = Underweight. 18.5–24.9 = Normal. 25–29.9 = Overweight. 30+ = Obese.",
        "diet": "A balanced diet includes proteins, carbs, healthy fats, vitamins, minerals and water. Eat plenty of fruits, vegetables and whole grains. Limit sugar, salt and processed foods.",
        "exercise": "WHO recommends at least 150 minutes of moderate aerobic activity per week. Include strength training 2+ days/week. Regular exercise improves heart health, mood and longevity.",
        "sleep": "Adults need 7–9 hours of sleep per night. Good sleep improves immunity, memory, mood and metabolism. Maintain a consistent sleep schedule.",
        "stress": "Chronic stress raises blood pressure and weakens immunity. Manage it with deep breathing, meditation, exercise, social connections and hobbies.",
        "water": "Drink 8–10 glasses (2–2.5 liters) of water daily. More if you exercise or live in a hot climate. Staying hydrated supports kidneys, joints and energy.",
        "cholesterol": "Total cholesterol < 200 mg/dL is desirable. LDL ('bad') < 100. HDL ('good') > 60 is protective. Triglycerides < 150 mg/dL.",
        "oxygen": "Normal blood oxygen (SpO2) is 95–100%. Below 90% is low and requires medical attention. Monitor using a pulse oximeter.",
        "headache": "Common causes: dehydration, stress, lack of sleep, eye strain. Drink water, rest and take OTC pain relievers if needed. Persistent or severe headaches warrant a doctor visit.",
        "fever": "Rest, stay hydrated and take paracetamol/ibuprofen for fever above 100.4°F. Seek emergency care if fever exceeds 103°F or is accompanied by stiff neck or rash.",
        "covid": "COVID-19 symptoms include fever, cough, fatigue, loss of smell/taste. Get vaccinated, wear masks in crowds, and wash hands frequently. Consult a doctor if symptoms worsen.",
        "diabetes": "Type 1 is autoimmune; Type 2 is lifestyle-related. Manage with diet, exercise, medication and regular monitoring. HbA1c < 7% is the target for most patients.",
        "appointment": "You can book an appointment using the Appointments section. Choose your doctor, department, date and time. You'll receive a confirmation immediately.",
        "prescription": "Prescriptions are managed in the Prescriptions section. Always take medications as directed. Do not stop medications abruptly without consulting your doctor.",
        "hello": "Hello! I'm MedBot, your health assistant. Ask me about vitals, medications, diet, exercise or any health concern. How can I help you today?",
        "hi": "Hi there! I'm here to help with all your health questions. Ask me about heart rate, blood pressure, sugar levels, nutrition, exercise or how to use this app.",
        "help": "I can help with: ❤️ Heart rate | 🌡️ Temperature | 💉 Blood pressure | 🍬 Sugar levels | 🏃 Exercise | 🥗 Diet | 💊 Medications | 😴 Sleep | 🧠 Stress management. What would you like to know?",
    }
    for key, val in responses.items():
        if key in msg:
            return val
    return ("I'm MedBot, your AI health assistant! I can answer questions about vitals (heart rate, BP, sugar, temperature), "
            "nutrition, exercise, sleep and medications. For serious medical concerns, please consult a qualified healthcare professional. "
            "Try asking: 'What is normal blood pressure?' or 'How much water should I drink?'")

# ---------- Reports ----------
@app.route("/reports")
def reports():
    if "user" not in session:
        return redirect(url_for("login"))
    user_vitals = [v for v in vitals_db if v["user"] == session["user"]]
    return render_template("reports.html", vitals=user_vitals)

# ---------- Profile ----------
@app.route("/profile", methods=["GET", "POST"])
def profile():
    if "user" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        users_db[session["user"]]["name"] = request.form.get("name")
        session["name"] = request.form.get("name")
        return redirect(url_for("profile"))
    return render_template("profile.html", user=users_db[session["user"]])

if __name__ == "__main__":
    # Seed some demo data
    vitals_db.append({"id":1,"user":"patient","heart_rate":"72","temperature":"98.6","systolic":"118","diastolic":"76","sugar_level":"95","weight":"70","oxygen":"98","notes":"Morning check","timestamp":"2024-06-01 08:00"})
    vitals_db.append({"id":2,"user":"patient","heart_rate":"80","temperature":"99.1","systolic":"125","diastolic":"82","sugar_level":"105","weight":"70","oxygen":"97","notes":"Post lunch","timestamp":"2024-06-02 13:00"})
    appointments_db.append({"id":1,"user":"patient","patient_name":"John Doe","doctor":"Dr. Sarah Smith","department":"Cardiology","date":"2024-06-10","time":"10:00","reason":"Routine checkup","status":"Scheduled","created":"2024-06-01"})
    prescriptions_db.append({"id":1,"user":"patient","patient_name":"John Doe","doctor":"Dr. Sarah Smith","medication":"Metformin 500mg","dosage":"500mg","frequency":"Twice daily","duration":"30 days","instructions":"Take with meals","date":"2024-06-01","status":"Active"})
    app.run(debug=True, port=5000)
