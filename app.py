from flask import Flask, render_template, request, redirect
import os
app = Flask(__name__)

inscritos = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/inscripcion', methods=['GET', 'POST'])
def inscripcion():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']

        inscritos.append({
            "nombre": nombre,
            "email": email,
            "telefono": telefono
        })

        return redirect('/inscritos')

    return render_template('inscripcion.html')

@app.route('/inscritos')
def lista():
    return render_template('inscritos.html', inscritos=inscritos)

if __name__ == '__main__':
    port = int(os.environ.get("PORT",10000))
    app.run(host="0.0.0.0", port=port)