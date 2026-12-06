from flask import Blueprint, jsonify, request
from .task_manager import get_tasks, add_task, update_task, delete_task
from .schedule_manager import get_schedule, add_schedule, delete_schedule
from .time_tracker import get_activities, current_activity, start_activity, stop_activity
from .habit_manager import get_habits, add_habit, mark_habit, delete_habit
from .analytics import get_summary, generate_all_charts

api = Blueprint("api", __name__, url_prefix="/api")

def result(fn):
    try:
        return jsonify({"ok": True, "data": fn()})
    except (ValueError, TypeError) as exc:
        return jsonify({"ok": False, "error": str(exc)}), 400

@api.get("/tasks")
def tasks_list():
    return jsonify(get_tasks())

@api.post("/tasks")
def tasks_add():
    d = request.get_json(force=True)
    return result(lambda: add_task(d.get("title",""), d.get("category","Personal"), d.get("priority","Medium"),
                                   d.get("due_date",""), d.get("estimated_minutes",30)))

@api.patch("/tasks/<task_id>")
def tasks_update(task_id):
    return result(lambda: update_task(task_id, **request.get_json(force=True)))

@api.delete("/tasks/<task_id>")
def tasks_delete(task_id):
    return result(lambda: (delete_task(task_id), {"message":"Task deleted"})[1])

@api.get("/schedule")
def schedule_list():
    return jsonify(get_schedule())

@api.post("/schedule")
def schedule_add():
    d = request.get_json(force=True)
    return result(lambda: add_schedule(d.get("title",""), d.get("day",""), d.get("start_time",""),
                                       d.get("end_time",""), d.get("notes","")))

@api.delete("/schedule/<schedule_id>")
def schedule_delete(schedule_id):
    return result(lambda: (delete_schedule(schedule_id), {"message":"Schedule deleted"})[1])

@api.get("/activities")
def activities_list():
    return jsonify({"activities":get_activities(), "running":current_activity()})

@api.post("/timer/start")
def timer_start():
    d = request.get_json(force=True)
    return result(lambda: start_activity(d.get("activity",""), d.get("category","Study")))

@api.post("/timer/stop")
def timer_stop():
    return result(stop_activity)

@api.get("/habits")
def habits_list():
    return jsonify(get_habits())

@api.post("/habits")
def habits_add():
    d = request.get_json(force=True)
    return result(lambda: add_habit(d.get("name",""), d.get("category","Personal"), d.get("target_per_week",5)))

@api.post("/habits/mark")
def habits_mark():
    d = request.get_json(force=True)
    return result(lambda: mark_habit(d.get("name","")))

@api.delete("/habits/<path:name>")
def habits_delete(name):
    return result(lambda: (delete_habit(name), {"message":"Habit deleted"})[1])

@api.get("/analytics")
def analytics():
    return jsonify(get_summary())

@api.post("/analytics/charts")
def charts():
    return result(generate_all_charts)
