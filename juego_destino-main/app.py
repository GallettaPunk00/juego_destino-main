from flask import Flask, render_template, request, session, redirect
import random

app = Flask(__name__)
app.secret_key = "clave_secreta"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    session['nombre'] = request.form['nombre']
    session['color'] = request.form['color']
    session['animal'] = request.form['animal']
    session['ciudad'] = request.form['ciudad']
    return redirect('/futuro')

@app.route('/futuro')
def futuro():
    mensajes = [
        "¡Tu futuro es brillante! Prepárate para grandes sorpresas.",
        "Cuidado con los cambios repentinos... algo inesperado viene.",
        "La suerte estará de tu lado, pero solo si te mantienes positivo.",
        "Una gran oportunidad se presentará cuando menos lo esperes.",
        "Puede que tengas que tomar una difícil decisión pronto."
    ]
    prediccion = random.choice(mensajes)
    return render_template('futuro.html', prediccion=prediccion)

if __name__ == "__main__":
    app.run(debug=True)
