from flask import Flask, request, jsonify
from logic_function import add_task, remove_task, show_task

app = Flask(__name__)

@app.route("/tasks", methods = ["POST"])
def api_add():
    data = request.get_json()
    if not data or "task" not in data:
        return jsonify({"error": "task is required"}), 400
    tasks = add_task(data["task"])
    return jsonify(tasks), 201

@app.route("/tasks", methods = ["GET"])
def api_show():
    return jsonify(show_task()), 200

@app.route("/tasks/<int:task_id>", methods = ["DELETE"])
def api_delete(task_id):
    if remove_task(task_id):
        return jsonify({"message": "Task deleted successfully"}), 200
    else:
        return jsonify({"message": "Task not found"}), 404

@app.route("/")
def home():
    return "Welcome to the ToDo API"

if __name__ == "__main__":
    app.run(debug=True)