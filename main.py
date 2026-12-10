"""Python port of fitness-coach-ai."""
import json


def coach(profile, logs):
    goal, equipment, days = (profile[key] for key in ("goal", "equipment", "days"))
    if goal not in ("strength", "consistency") or equipment not in ("bodyweight", "dumbbells") or type(days) is not int or not 1 <= days <= 4:
        raise ValueError("Invalid profile")
    for log in logs:
        if type(log.get("effort")) is not int or not 1 <= log["effort"] <= 10 or type(log.get("completed")) is not bool or type(log.get("discomfort")) is not bool:
            raise ValueError("Invalid workout log")
    recent = logs[-4:]
    if any(log["discomfort"] for log in recent):
        return {"sessions": [], "reason": "Recent discomfort flagged. Pause the automatic plan."}
    recover = any(log["effort"] >= 9 for log in recent)
    low_adherence = sum(not log["completed"] for log in recent) >= 2
    movements = ["Goblet squat", "Dumbbell row", "Dumbbell floor press"] if equipment == "dumbbells" else ["Chair squat", "Wall push-up", "Glute bridge"]
    count = max(1, days - 1) if recover or low_adherence else days
    sets = 3 if goal == "strength" and not (recover or low_adherence) else 2
    reason = "High recent effort" if recover else "Recent sessions missed" if low_adherence else "Requested goal and availability"
    return {"sessions": [{"day": i * 2 + 1, "movements": movements, "sets": sets} for i in range(count)], "reason": reason}


def demo():
    profile = {"goal": "strength", "equipment": "dumbbells", "days": 3}
    result = coach(profile, [{"effort": 9, "completed": True, "discomfort": False}])
    assert len(result["sessions"]) == 2 and result["sessions"][0]["sets"] == 2
    assert len(coach(profile, [])["sessions"]) == 3
    assert not coach(profile, [{"effort": 2, "completed": False, "discomfort": True}])["sessions"]
    return result

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
