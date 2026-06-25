from flask import Flask, request, jsonify

from flask_cors import CORS

import sqlite3

app = Flask(__name__)

CORS(app)

# Create database and table

def init_db():

    conn = sqlite3.connect("todo.db")

    c = conn.cursor()

    c.execute("""

        CREATE TABLE IF NOT EXISTS todos (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT,

            completed INTEGER DEFAULT 0

        )

    """)

    conn.commit()

    conn.close()

init_db()

# Create Todo

@app.route('/todos', methods=['POST'])

def create():

    data = request.get_json()

    conn = sqlite3.connect("todo.db")

    c = conn.cursor()

    c.execute(

        "INSERT INTO todos (title) VALUES (?)",

        (data['title'],)

    )

    conn.commit()

    conn.close()

    return jsonify({"message": "created"})

# Get All Todos

@app.route('/todos', methods=['GET'])

def get_all():

    conn = sqlite3.connect("todo.db")

    c = conn.cursor()

    c.execute("SELECT * FROM todos")

    rows = c.fetchall()

    conn.close()

    result = []

    for r in rows:

        result.append({

            "id": r[0],

            "title": r[1],

            "completed": bool(r[2])

        })

    return jsonify(result)

# Update Todo

@app.route('/todos/<int:id>', methods=['PUT'])

def update(id):

    data = request.get_json()

    conn = sqlite3.connect("todo.db")

    c = conn.cursor()

    c.execute(

        "UPDATE todos SET title=? WHERE id=?",

        (data['title'], id)

    )

    conn.commit()

    conn.close()

    return jsonify({"message": "todo updated"})

# Mark as Complete

@app.route('/todos/<int:id>/read', methods=['PATCH'])

def mark_complete(id):

    conn = sqlite3.connect("todo.db")

    c = conn.cursor()

    c.execute(

        "UPDATE todos SET completed=1 WHERE id=?",

        (id,)

    )

    conn.commit()

    conn.close()

    return jsonify({"message": "updated"})

# Delete Todo

@app.route('/todos/<int:id>', methods=['DELETE'])

def delete(id):

    conn = sqlite3.connect("todo.db")

    c = conn.cursor()

    c.execute(

        "DELETE FROM todos WHERE id=?",

        (id,)

    )

    conn.commit()

    conn.close()

    return jsonify({"message": "deleted"})

if __name__ == "__main__":

    app.run(debug=True)