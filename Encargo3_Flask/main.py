from flask import Flask, render_template, request

# 1. Inicializa la aplicación Flask
app = Flask(__name__)


# Enrutamiento para la página de inicio (Menú Principal)
@app.route('/')
def index():
    return render_template('menu.html')


# ----------------------------------------------------
# 2. LÓGICA DEL EJERCICIO 1 (Notas)
# ----------------------------------------------------
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # ... (Tu código de procesamiento de notas) ...
        try:
            nota1 = float(request.form['nota1'])
            # ... (resto de notas y asistencia) ...

            promedio = (nota1 + float(request.form['nota2']) + float(request.form['nota3'])) / 3
            asistencia = float(request.form['asistencia'])

            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

            return render_template('formulario_notas.html',
                                   promedio=f"{promedio:.1f}",
                                   estado=estado)
        except ValueError:
            return "Error: Ingrese solo valores numéricos.", 400

    return render_template('formulario_notas.html')


# ----------------------------------------------------
# 3. LÓGICA DEL EJERCICIO 2 (Nombres)
# ----------------------------------------------------
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        nombres = [nombre1, nombre2, nombre3]
        nombre_mas_largo = ""
        max_caracteres = -1

        for nombre in nombres:
            longitud = len(nombre)
            if longitud > max_caracteres:
                max_caracteres = longitud
                nombre_mas_largo = nombre

        return render_template('formulario_nombres.html',
                               nombre_largo=nombre_mas_largo,
                               cantidad_caracteres=max_caracteres)

    return render_template('formulario_nombres.html')


# Ejecutar la aplicación
if __name__ == '__main__':
    app.run(debug=True)