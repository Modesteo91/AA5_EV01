"""
Servicio web de registro e inicio de sesion (AA5_EV01 / AA5_EV02)
Aprendiz: Alejandro Sepulveda Ardila - Ficha 3336915

Endpoints:
  POST /registro -> registra un usuario nuevo
  POST /login    -> valida usuario y contrasena
"""
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
# Permite que las tildes se vean bien en las respuestas JSON
app.json.ensure_ascii = False

# "Base de datos" en memoria: {usuario: contrasena_cifrada}
# Si reinicias el servidor, los usuarios registrados se borran.
usuarios = {}


def leer_datos():
    """Lee usuario y contrasena del JSON enviado. Devuelve (usuario, contrasena)."""
    datos = request.get_json(silent=True) or {}
    usuario = str(datos.get("usuario", "")).strip()
    contrasena = str(datos.get("contrasena", ""))
    return usuario, contrasena


@app.route("/registro", methods=["POST"])
def registro():
    """Registra un usuario nuevo."""
    usuario, contrasena = leer_datos()

    # Validar que lleguen los dos campos
    if not usuario or not contrasena:
        return jsonify({"mensaje": "Error: usuario y contrasena son obligatorios"}), 400

    # Validar que el usuario no exista
    if usuario in usuarios:
        return jsonify({"mensaje": "Error: el usuario ya existe"}), 409

    # Guardar la contrasena cifrada (nunca en texto plano)
    usuarios[usuario] = generate_password_hash(contrasena)
    return jsonify({"mensaje": "Usuario registrado correctamente"}), 201


@app.route("/login", methods=["POST"])
def login():
    """Inicia sesion: valida usuario y contrasena."""
    usuario, contrasena = leer_datos()

    # Campos vacios
    if not usuario or not contrasena:
        return jsonify({"mensaje": "Error en la autenticación: faltan datos"}), 400

    # Usuario existe y la contrasena coincide
    if usuario in usuarios and check_password_hash(usuarios[usuario], contrasena):
        return jsonify({"mensaje": "Autenticación satisfactoria"}), 200

    # Usuario no existe o contrasena incorrecta
    return jsonify({"mensaje": "Error en la autenticación"}), 401


if __name__ == "__main__":
    # Servidor local en http://127.0.0.1:5000
    app.run(host="127.0.0.1", port=5000, debug=True)
