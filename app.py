from flask import Flask
from flask import render_template
from flask import request

app = Flask(__name__)


@app.route("/")
def inicio():

    return render_template("index.html")


@app.route("/ejercicio1")
def ejercicio1():

    return render_template("ejercicio1.html")


@app.route("/calcular", methods=["POST"])
def calcular():

    nombre = request.form["nombre"]
    edad = int(request.form["edad"])
    tarros = int(request.form["tarros"])

    precio_tarro = 9000

    total = tarros * precio_tarro

    descuento = 0

    if edad >= 18 and edad <= 30:

        descuento = 0.15

    elif edad > 30:

        descuento = 0.25

    total_pagar = total - (total * descuento)

    return render_template(
        "ejercicio1.html",
        nombre=nombre,
        total=total,
        total_pagar=int(total_pagar)
    )


@app.route("/ejercicio2")
def ejercicio2():

    return render_template("ejercicio2.html")


@app.route("/login", methods=["POST"])
def login():

    usuario = request.form["usuario"]
    password = request.form["password"]

    mensaje = ""

    if usuario == "juan" and password == "admin":

        mensaje = "Bienvenido administrador juan"

    elif usuario == "pepe" and password == "user":

        mensaje = "Bienvenido usuario pepe"

    else:

        mensaje = "Usuario o contraseña incorrectos"

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje
    )


if __name__ == "__main__":

    app.run(debug=True)
