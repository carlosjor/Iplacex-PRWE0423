from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1")
def ejercicio1():
    return render_template("ejercicio1.html")


@app.route("/resultado1", methods=["POST"])
def resultado1():
    try:
        nombre = request.form.get("nombre", "").strip()
        edad = int(request.form.get("edad", "0"))
        tarros = int(request.form.get("tarros", "0"))

        if not nombre or edad < 0 or tarros <= 0:
            return render_template("error.html", mensaje="Datos invalidos")

        precio = 9000
        total = tarros * precio

        if 18 <= edad <= 30:
            descuento = 0.15
        elif edad > 30:
            descuento = 0.25
        else:
            descuento = 0.0

        total_descuento = int(total * (1 - descuento))
        descuento_porcentaje = int(descuento * 100)
        descuento_monto = total - total_descuento

        return render_template(
            "resultado1.html",
            nombre=nombre,
            total=total,
            total_descuento=total_descuento,
            descuento_porcentaje=descuento_porcentaje,
            descuento_monto=descuento_monto,
        )
    except (TypeError, ValueError):
        return render_template("error.html", mensaje="Error en los datos ingresados")


@app.route("/ejercicio2")
def ejercicio2():
    return render_template("ejercicio2.html")


@app.route("/resultado2", methods=["POST"])
def resultado2():
    usuario = request.form.get("usuario", "")
    password = request.form.get("password", "")

    if usuario == "juan" and password == "admin":
        mensaje = f"Bienvenido administrador {usuario}"
    elif usuario == "pepe" and password == "user":
        mensaje = f"Bienvenido usuario {usuario}"
    else:
        mensaje = "Usuario o contrasena incorrectos"

    return render_template("resultado2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)
