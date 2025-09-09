const taskList = document.getElementById("task-list");
const taskForm = document.getElementById("task-form");

const API_URL = "/api/tasks/";

// Get CSRF token from cookie
function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== "") {
    const cookies = document.cookie.split(";");
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.startsWith(name + "=")) {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}
const csrftoken = getCookie("csrftoken");

// Fetch tasks
function loadTasks() {
  fetch(API_URL)
    .then((res) => res.json())
    .then((data) => {
      taskList.innerHTML = "";
      data.forEach((task) => {
        const div = document.createElement("div");
        div.className = "task-card";
        div.innerHTML = `
          <h3>${task.title}</h3>
          <p>${task.description}</p>
          <p><strong>Status:</strong> ${task.status}</p>
          <p><strong>Due:</strong> ${task.due_date}</p>
          <button onclick="markComplete(${task.id})">Complete</button>
          <button onclick="deleteTask(${task.id})">Delete</button>
        `;
        taskList.appendChild(div);
      });
    })
    .catch((err) => console.error("Error loading tasks:", err));
}

// Add new task
if (taskForm) {
  taskForm.addEventListener("submit", (e) => {
    e.preventDefault();

    const newTask = {
      title: document.getElementById("title").value,
      description: document.getElementById("description").value,
      due_date: document.getElementById("due_date").value,
    };

    fetch(API_URL, {
      method: "POST",
      headers: { 
        "Content-Type": "application/json",
        "X-CSRFToken": csrftoken
      },
      body: JSON.stringify(newTask),
    })
      .then(async (res) => {
        if (!res.ok) {
          const errData = await res.json();
          throw errData;
        }
        return res.json();
      })
      .then(() => {
        taskForm.reset();
        loadTasks();
      })
      .catch((err) => {
        console.error("Create task failed:", err);
        alert("⚠️ Could not create task:\n" + JSON.stringify(err));
      });
  });
}

// Mark task as complete
function markComplete(id) {
  fetch(`/api/tasks/${id}/complete/`, { 
    method: "POST",
    headers: { "X-CSRFToken": csrftoken }
  })
    .then(() => loadTasks())
    .catch((err) => console.error("Complete task error:", err));
}

// Delete task
function deleteTask(id) {
  fetch(`/api/tasks/${id}/`, { 
    method: "DELETE",
    headers: { "X-CSRFToken": csrftoken }
  })
    .then(() => loadTasks())
    .catch((err) => console.error("Delete task error:", err));
}

document.addEventListener("DOMContentLoaded", loadTasks);
