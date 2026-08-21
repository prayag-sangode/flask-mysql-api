from flask import Flask, request, jsonify
from flask_mysql import MySQL
from prometheus_flask_exporter import PrometheusMetrics
import config

app = Flask(__name__)
app.config['MYSQL_DATABASE_HOST'] = config.MYSQL_HOST
app.config['MYSQL_DATABASE_USER'] = config.MYSQL_USER
app.config['MYSQL_DATABASE_PASSWORD'] = config.MYSQL_PASSWORD
app.config['MYSQL_DATABASE_DB'] = config.MYSQL_DB

mysql = MySQL(app)
metrics = PrometheusMetrics(app)

@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"message": "Hello from Flask API!"})

@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (data['name'], data['email']))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"status": "user added"}), 201

@app.route('/users', methods=['GET'])
def get_users():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email FROM users")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify([{"id": r[0], "name": r[1], "email": r[2]} for r in rows])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
