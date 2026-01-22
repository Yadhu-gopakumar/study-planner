import joblib
from datetime import date

# Load trained model
model = joblib.load("study_planner.pkl")

# Sample user subjects
subjects = [
    {
        "name": "Email Security",
        "difficulty": 3,          # hard
        "available_hours": 2.0,   # hours per day
        "exam_date": date(2026, 2, 10),
        "previous_score": 45
    },
    {
        "name": "Machine Learning",
        "difficulty": 2,          # medium
        "available_hours": 1.5,
        "exam_date": date(2026, 2, 20),
        "previous_score": 70
    },
    {
        "name": "Database Management Systems",
        "difficulty": 1,          # easy
        "available_hours": 1.0,
        "exam_date": date(2026, 3, 5),
        "previous_score": 80
    },
    {
        "name": "Computer Networks",
        "difficulty": 3,          # hard
        "available_hours": 2.5,
        "exam_date": date(2026, 2, 5),
        "previous_score": 40
    }
]

def generate_study_plan(subjects):
    plans = []

    for s in subjects:
        # ✅ avoid negative days_left
        days_left = max(1, (s["exam_date"] - date.today()).days)

        X = [[
            s["difficulty"],
            s["available_hours"],
            days_left,
            s["previous_score"]
        ]]

        time_alloc, priority, revision = model.predict(X)[0]

        # ✅ safety clamping
        time_alloc = max(0.5, min(round(time_alloc, 2), s["available_hours"]))
        priority = max(1, min(int(priority), 5))
        revision = max(1, int(revision))

        plans.append({
            "subject": s["name"],
            "time_per_day": time_alloc,
            "priority": priority,
            "revision_every_days": revision
        })

    # sort by priority (1 = highest)
    return sorted(plans, key=lambda x: x["priority"])


# ------------------ TEST RUN ------------------
if __name__ == "__main__":
    study_plan = generate_study_plan(subjects)

    for i, plan in enumerate(study_plan, 1):
        print(f"{i}. Subject: {plan['subject']}")
        print(f"   Time per day: {plan['time_per_day']} hours")
        print(f"   Priority: {plan['priority']}")
        print(f"   Revision every: {plan['revision_every_days']} days\n")

