from datetime import datetime

def generate_study_plan(course, exam_date):
    exam = datetime.strptime(exam_date, "%Y-%m-%d")
    today = datetime.now()
    days = (exam - today).days

    phases = []

    if days > 30:
        phases.extend([
            "基础学习阶段",
            "强化刷题阶段",
            "考前冲刺阶段"
        ])
    elif days > 14:
        phases.extend([
            "重点强化阶段",
            "考前冲刺阶段"
        ])
    else:
        phases.append("高强度复习阶段")

    return {
        "course": course,
        "days_left": days,
        "phases": phases,
        "daily_hours": 3
    }