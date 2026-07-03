from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def inicio():
    try:
        conexion = mysql.connector.connect(
            host="mysql",
            user="root",
            password="1234",
            database="holamundo"
        )

        if conexion.is_connected():
            conexion.close()
            return "Hola Mundo! Conectado correctamente a MySQL con Docker."

    except Exception as e:
        return f"Error al conectar: {e}"

app.run(host="0.0.0.0", port=5000)