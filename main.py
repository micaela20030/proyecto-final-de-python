from flask import Flask, render_template

app = Flask(__name__, template_folder='tienda-sanrio-tarea-main', static_folder='tienda-sanrio-tarea-main', static_url_path='')

lista_juegos = {
    1: "https://scratch.mit.edu/projects/619680438/embed",
    2: "https://scratch.mit.edu/projects/639710903/embed",
    3: "https://scratch.mit.edu/projects/738781955/embed",
    4: "https://scratch.mit.edu/projects/53254720/embed",
    5: "https://scratch.mit.edu/projects/571976174/embed"
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/juegos')
def juegos():
    return render_template('juegos.html')

@app.route('/juego/<int:num_juego>')
def juegos_abiertos(num_juego):
    juego = lista_juegos.get(num_juego)

    if juego:
        return render_template("juegos_abiertos.html", juego=juego)
    else:
        return "Juego no encontrado"

if __name__ == '__main__':
    app.run(debug=True)


