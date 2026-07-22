from database import create_database, save_plan, get_plans
from flask import Flask, render_template, request
from dotenv import load_dotenv
from agents import PlannerAgent, Reminder, Performance
import os
import random

load_dotenv()

print("API Key:", os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)

planner = PlannerAgent()
reminder = Reminder()
performance = Performance()


create_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/plan", methods=["POST"])
def plan():
    quotes = [
    "📚 Success comes from consistency.",
    "💪 Study now, shine later.",
    "🚀 Small progress every day adds up.",
    "🏆 Believe in yourself!"
]

    quote = random.choice(quotes)

    subject = request.form["subject"]
    hours = request.form["hours"]
    exam = request.form["exam"]

    study_plan = planner.create_plan(subject, hours, exam)

    save_plan(subject, hours, exam, study_plan)

    message = reminder.get_reminder()

    tasks = []

    if "Today's Tasks:" in study_plan:

        task_section = study_plan.split("Today's Tasks:")[1]

        for line in task_section.split("\n"):

            if line.startswith("-"):
                tasks.append(line.replace("-", "").strip())

    return render_template(
        "dashboard.html",
        subject=subject,
        hours=hours,
        exam=exam,
        study_plan=study_plan,
        tasks=tasks,
        reminder=message
    )


@app.route("/history")
def history():

    plans = get_plans()

    return render_template(
        "history.html",
        plans=plans
    )


@app.route("/performance")
def performance_page():

    completed = 3
    total = 4

    progress, message = performance.get_result(completed, total)

    return render_template(
        "performance.html",
        progress=progress,
        message=message
    )

@app.route("/about")
def about():
    return render_template("about.html")
if __name__ == "__main__":
    app.run(debug=True)