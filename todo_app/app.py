
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL

app = Flask(__name__)

# --- Database Config ---
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'todo_db'
app.config['SECRET_KEY'] = 'your_secret_key_123'

mysql = MySQL(app)

# --- Routes ---

@app.route('/')
def index():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
    tasks = cursor.fetchall()
    cursor.close()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    title = request.form['title']
    description = request.form['description']

    if title:
        cursor = mysql.connection.cursor()
        cursor.execute("INSERT INTO tasks (title, description) VALUES (%s, %s)", (title, description))
        mysql.connection.commit()
        cursor.close()
        flash('Task added successfully!', 'success')
    else:
        flash('Task title is required!', 'error')

    return redirect(url_for('index'))

@app.route('/toggle/<int:id>')
def toggle_task(id):
    cursor = mysql.connection.cursor()
    cursor.execute("UPDATE tasks SET completed = NOT completed WHERE id = %s", [id])
    mysql.connection.commit()
    cursor.close()
    flash('Task status updated!', 'success')
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_task(id):
    cursor = mysql.connection.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = %s", [id])
    mysql.connection.commit()
    cursor.close()
    flash('Task deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)

