import math


def calculate_attendance(attended, total, target=0.75):
    if total <= 0:
        return {
            "percentage": 0,
            "status": "Red",
            "needed": 0
        }

    current_percentage = (attended / total) * 100

    needed = math.ceil(((target * total) - attended) / (1 - target))
    needed = max(0, needed)

    if current_percentage >= 80:
        status = "Green"
    elif current_percentage >= 70:
        status = "Yellow"
    else:
        status = "Red"

    return {
        "percentage": round(current_percentage, 2),
        "status": status,
        "needed": needed
    }