import psycopg2

DB = {
    "database": "Crud-Flask",
    "host": "127.0.0.1",
    "user": "postgres",
    "password": "Limonada01",
    "port": 5432,
}

conn = psycopg2.connect(**DB)
cur = conn.cursor()

cur.execute(
    """
CREATE TABLE IF NOT EXISTS users (
    id   SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);
"""
)

# insere exemplos só se estiver vazia
cur.execute("SELECT COUNT(*) FROM users;")
(count,) = cur.fetchone()
if count == 0:
    cur.execute(
        """
        INSERT INTO users (name) VALUES
        ('WELLITON'),('JOÃO'),('MARIA');
    """
    )

conn.commit()
cur.close()
conn.close()
print("Seed ok.")
