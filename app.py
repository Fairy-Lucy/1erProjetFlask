from flask import Flask, render_template, request, redirect
import psycopg2
app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        dbname="flask_test",
        user="postgres",
        password="",
        host="localhost"
    )
    return conn
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/page2')
def page2():
    return render_template('page2.html')

@app.route('/add', methods=('GET', 'POST'))
def add_user():
    if request.method == 'POST':
        nom = request.form['nom']

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO utilisateur (nom) VALUES (%s)", (nom,))
        conn.commit()
        cur.close()
        conn.close()

        return redirect('/users')

    return render_template('form.html')
@app.route('/users')
def users():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM utilisateur")
    users = cur.fetchall()
    cur.close()
    conn.close()

    return render_template('users.html', users=users)

if __name__ == '__main__':
    app.run(debug=True)
