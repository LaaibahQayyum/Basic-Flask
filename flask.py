from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory task list (no persistence)
tasks = [
    {"id": 1, "title": "Learn Flask", "done": False},
    {"id": 2, "title": "Submit lab report", "done": True}
]

@app.route('/')
def home():
    return "Welcome to the Flask To-Do App!"

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/add', methods=['POST'])
def add_task():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({"error": "Invalid data"}), 400
    task = {
        "id": len(tasks) + 1,
        "title": data['title'],
        "done": False
    }
    tasks.append(task)
    return jsonify(task), 201

@app.route('/delete/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return jsonify({"message": "Task deleted"})

@app.route('/debug', methods=['GET'])
def debug_info():
    # Intentional security issue: returning sensitive info
    return jsonify({"debug": True, "secret_key": "12345"})

if __name__ == '__main__':
    app.run(debug=True)  # Debug mode enabled (security issue)
