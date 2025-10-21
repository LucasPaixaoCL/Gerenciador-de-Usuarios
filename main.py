import psycopg2
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DB = {
    "database": "Crud-Flask",
    "host": "127.0.0.1",
    "user": "postgres",
    "password": "Limonada01",
    "port": 5432,
}


def db_conn():
    return psycopg2.connect(**DB)


@app.get("/")
def root():
    return redirect(url_for("index"))


@app.get("/listagem")
def index():
    conn = db_conn()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT id, name,
            ROW_NUMBER() OVER (ORDER BY id) AS pos
        FROM users
        ORDER BY id;
    """
    )
    data = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("index.html", data=data)


@app.post("/create")
def create():
    name = request.form.get("name", "").strip()
    if not name:
        return redirect(url_for("index"))
    conn = db_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name) VALUES (%s);", (name,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for("index"))


@app.post("/update")
def update():
    user_id = request.form.get("id")
    name = request.form.get("name", "").strip()
    if not (user_id and name):
        return redirect(url_for("index"))
    conn = db_conn()
    cur = conn.cursor()
    cur.execute("UPDATE users SET name = %s WHERE id = %s;", (name, user_id))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for("index"))


# HTML envia POST /delete com id no body
@app.post("/delete")
def delete():
    user_id = request.form.get("id")
    if not user_id:
        return redirect(url_for("index"))
    conn = db_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE id = %s;", (user_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
