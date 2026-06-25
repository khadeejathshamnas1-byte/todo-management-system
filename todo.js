const API = "http://127.0.0.1:5000";

async function loadTodos() {

    const res = await fetch(`${API}/todos`);

    const todos = await res.json();

    const list = document.getElementById("todoList");

    list.innerHTML = "";

    todos.forEach(todo => {

        const li = document.createElement("li");

        li.innerHTML = `

            <span style="${todo.completed ? 'text-decoration: line-through; color: green;' : ''}">

                ${todo.title}

            </span>

            <div>

                <button onclick="updateTodo(${todo.id})">

                    Edit

                </button>

                <button onclick="markComplete(${todo.id})">

                    Complete

                </button>

                <button class="delete-btn" onclick="deleteTodo(${todo.id})">

                    Delete

                </button>

            </div>

        `;

        list.appendChild(li);

    });

}

async function addTodo() {

    const title = document.getElementById("title").value;

    if (!title) return;

    await fetch(`${API}/todos`, {

        method: "POST",

        headers: {

            "Content-Type": "application/json"

        },

        body: JSON.stringify({

            title: title

        })

    });

    document.getElementById("title").value = "";

    loadTodos();

}

async function updateTodo(id) {

    const newTitle = prompt("Enter new title:");

    if (!newTitle) return;

    await fetch(`${API}/todos/${id}`, {

        method: "PUT",

        headers: {

            "Content-Type": "application/json"

        },

        body: JSON.stringify({

            title: newTitle

        })

    });

    loadTodos();

}

async function markComplete(id) {

    await fetch(`${API}/todos/${id}/read`, {

        method: "PATCH"

    });

    loadTodos();

}

async function deleteTodo(id) {

    await fetch(`${API}/todos/${id}`, {

        method: "DELETE"

    });

    loadTodos();

}

loadTodos();