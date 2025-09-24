from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '¡Hola Mundo! Proyecto Flask vacío funcionando.'

# Esto es suficiente para el inicio