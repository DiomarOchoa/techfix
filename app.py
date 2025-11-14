from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/servicios')
def servicios():
    return render_template('services.html')

@app.route('/accesorios')
def accesorios():
    return render_template('accessories.html')

@app.route('/contacto')
def contacto():
    return render_template('contact.html')

# ✅ Nueva ruta para "Sobre Nosotros"
@app.route('/sobre-nosotros')
def sobre_nosotros():
    return render_template('sobre_nosotros.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
