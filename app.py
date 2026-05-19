from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Obtener los datos del formulario
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        # Cálculo del precio y descuento
        precio_tarro = 9000
        total = cantidad * precio_tarro

        # Aplicar descuento según la edad
        if 18 <= edad <= 30:
            descuento = 0.15  # 15% de descuento
        elif edad > 30:
            descuento = 0.25  # 25% de descuento
        else:
            descuento = 0  # Sin descuento

        # Calcular el descuento y total final
        descuento_monto = total * descuento
        total_final = total - descuento_monto

        # Mostrar la factura de pago
        return render_template('ejercicio1.html', nombre=nombre, edad=edad, cantidad=cantidad, 
                               total=total, descuento_monto=descuento_monto, total_final=total_final)

    return render_template('ejercicio1.html', nombre=None)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ""
    if request.method == 'POST':
        usuario = request.form['usuario']
        clave = request.form['clave']

        # Validar usuario y clave
        if usuario == 'juan' and clave == 'administrador':
            mensaje = f"Bienvenido {clave} {usuario}"
        elif usuario == 'pepe' and clave == 'user':
            mensaje = f"Bienvenido {clave} {usuario}"
        else:
            mensaje = "Usuario o contraseña incorrectos"
    
    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == "__main__":
    app.run(debug=True)
