from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# 👤 USERS LIST
users = []

# 📊 SCHEMES
schemes = [
{
"name":"Central Sector Scholarship",
"category":"scholarship",
"min_age":18,
"min_marks":80,
"max_income":800000,
"state":"all",
"last_date":"2026-10-31",
"link":"https://scholarships.gov.in"
},
{
"name":"AICTE Pragati Scholarship",
"category":"scholarship",
"min_age":18,
"min_marks":60,
"max_income":800000,
"state":"all",
"last_date":"2026-11-15",
"link":"https://www.aicte-india.org"
},
{
"name":"Tamil Nadu Laptop Scheme",
"category":"laptop",
"min_age":17,
"min_marks":70,
"max_income":500000,
"state":"tamil nadu",
"last_date":"2026-10-20",
"link":"https://tn.gov.in"
}
]

# 🏠 HOME
@app.route('/')
def home():
    return render_template("index.html")

# 📋 FORM
@app.route('/form')
def form():
    return render_template("form.html")

# 👤 PROFILE
@app.route('/profile')
def profile():
    return render_template("profile.html", users=users)

# ➕ ADD USER FROM PROFILE
@app.route('/add_user', methods=['POST'])
def add_user():
    email = request.form.get('email')

    if email and email not in users:
        users.append(email)

    return redirect(url_for('profile'))

# 🔔 NOTIFICATIONS
@app.route('/notifications')
def notifications():
    today = datetime.today()
    notify = []

    for scheme in schemes:
        last_date = datetime.strptime(scheme["last_date"], "%Y-%m-%d")
        days_left = (last_date - today).days

        if days_left <= 30:
            notify.append({
                "name": scheme["name"],
                "days_left": days_left
            })

    return render_template("notifications.html", notify=notify)

# 📊 RESULT (EMAIL SAVE HERE 🔥)
@app.route('/result', methods=['POST'])
def result():

    email = request.form.get('email')

    # 🔥 SAVE EMAIL FROM HOME FORM
    if email and email not in users:
        users.append(email)

    age = int(request.form['age'])
    marks = int(request.form['marks'])
    income = int(request.form['income'])
    state = request.form['state'].lower()
    category = request.form['category']
    search = request.form['search'].lower()

    results = []

    for scheme in schemes:

        if category != "all" and scheme["category"] != category:
            continue

        if search and search not in scheme["name"].lower():
            continue

        reasons = []

        if age < scheme["min_age"]:
            reasons.append("Age less than required")

        if marks < scheme["min_marks"]:
            reasons.append("Marks below required")

        if income > scheme["max_income"]:
            reasons.append("Income too high")

        if scheme["state"] != "all" and scheme["state"] != state:
            reasons.append("Not available in your state")

        today = datetime.today()
        last_date = datetime.strptime(scheme["last_date"], "%Y-%m-%d")
        days_left = (last_date - today).days

        scheme_result = {
            "name": scheme["name"],
            "category": scheme["category"],
            "link": scheme["link"],
            "last_date": scheme["last_date"],
            "days_left": days_left
        }

        if len(reasons) == 0:
            scheme_result["eligible"] = True
        else:
            scheme_result["eligible"] = False
            scheme_result["reasons"] = reasons

        results.append(scheme_result)

    return render_template("result.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)