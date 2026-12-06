from collections import Counter
from pathlib import Path
from .task_manager import get_tasks
from .time_tracker import get_activities

def get_summary():
    tasks = get_tasks()
    activities = get_activities()
    completed = sum(t["completed"] == "1" for t in tasks)
    minutes = sum(int(a.get("duration_minutes", 0) or 0) for a in activities)
    return {"total_tasks": len(tasks), "completed_tasks": completed,
            "pending_tasks": len(tasks)-completed, "tracked_minutes": minutes,
            "tracked_hours": round(minutes/60, 1)}

def generate_all_charts():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from collections import Counter
    out = Path(__file__).resolve().parent.parent / "visualizations"
    out.mkdir(exist_ok=True)
    tasks = get_tasks()
    labels = ["Completed", "Pending"]
    values = [sum(t["completed"] == "1" for t in tasks), sum(t["completed"] != "1" for t in tasks)]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(labels, values)
    ax.set_title("Task completion")
    ax.set_ylabel("Tasks")
    fig.tight_layout()
    fig.savefig(out / "task_completion.png")
    plt.close(fig)

    activities = get_activities()
    counts = Counter(a["category"] for a in activities)
    fig, ax = plt.subplots(figsize=(6, 4))
    if counts:
        ax.pie(list(counts.values()), labels=list(counts.keys()), autopct="%1.0f%%")
    else:
        ax.text(.5, .5, "No tracked activities yet", ha="center", va="center")
        ax.axis("off")
    ax.set_title("Activity breakdown")
    fig.tight_layout()
    fig.savefig(out / "activity_breakdown.png")
    plt.close(fig)
    return ["task_completion.png", "activity_breakdown.png"]
