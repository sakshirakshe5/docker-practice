import json
import os
from datetime import date

from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)

DATA_FILE = os.path.join("data", "tasks.json")

PAGE = """
<!DOCTYPE html>
<html>
<head>
  <title>Daily Tasks</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 500px; margin: 40px auto; padding: 0 16px; }
    h1 { margin-bottom: 4px; }
    .date { color: #666; margin-bottom: 20px; }
    form.add { display: flex; gap: 8px; margin-bottom: 20px; }
    input[type=text] { flex: 1; padding: 8px; }
    button { padding: 8px 12px; cursor: pointer; }
    ul { list-style: none; padding: 0; }
    li { display: flex; justify-content: space-between; align-items: center;
         padding: 8px 0; border-bottom: 1px solid #ddd; }
  </style>
</head>
<body>
  <h1>Hello Sakshi!</h1>
  <div class="date">{{ today }}</div>

  <form class="add" action="/add" method="post">
    <input type="text" name="task" placeholder="Add today's task" required>
    <button type="submit">Add</button>
  </form>

  {% if tasks %}
  <ul>
    {% for t in tasks %}
    <li>
      <span>{{ t }}</span>
      <form action="/delete/{{ loop.index0 }}" method="post">
        <button type="submit">Done</button>
      </form>
    </li>
    {% endfor %}
  </ul>
  {% else %}
  <p>No tasks yet. Add your first one above.</p>
  {% endif %}
</body>
</html>
"""


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE) as f:
        return json.load(f)


def save_tasks(tasks):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


@app.route("/")
def index():
    return render_template_string(
        PAGE, tasks=load_tasks(), today=date.today().strftime("%A, %d %B %Y")
    )


@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task", "").strip()
    if task:
        tasks = load_tasks()
        tasks.append(task)
        save_tasks(tasks)
    return redirect("/")


@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
