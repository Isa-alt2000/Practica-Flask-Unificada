from flask import Flask, render_template, request, redirect
import psycopg2

app = Flask(__name__)

def get_usuarios():
    conn = psycopg2.connect(
        dbname="proyecto_db",
        user="isa_admin",
        password="1234",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()
    cur.execute("SELECT id, nombre, correo FROM usuarios")
    usuarios = cur.fetchall()
    cur.close()
    conn.close()
    return usuarios

@app.route("/")
def index():
    usuarios = get_usuarios()
    return render_template("index.html", usuarios=usuarios)

@app.route('/agregar', methods=['POST'])
def agregar_usuario():
    id = request.form['id']
    nombre = request.form['nombre']
    correo = request.form['correo']
    
    conn = psycopg2.connect(
        dbname="proyecto_db",
        user="isa_admin",
        password="1234",
        host="localhost",
        port="5432"
    )
    
    cur = conn.cursor()
    cur.execute("INSERT INTO usuarios (id, nombre, correo) VALUES (%s, %s)", (nombre, correo))
    conn.commit()
    cur.close()
    conn.close()
    
    return redirect('/')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
