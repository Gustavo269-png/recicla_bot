from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return '''
        <h1>Meu Site em Flask</h1>
        <p><a href="/doom">Jogar DOOM agora</a></p>
    '''

@app.route("/doom")
def doom():
    return '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>DOOM no Flask</title>
            <style>
                body {
                    background: #111;
                    color: white;
                    text-align: center;
                    font-family: sans-serif;
                    margin: 0;
                    padding: 20px;
                }
                iframe {
                    width: 800px;
                    height: 550px;
                    border: 2px solid #444;
                }
            </style>
        </head>
        <body>
            <h1>DOOM (1993)</h1>
            <iframe src="https://thedoggybrad.github.io/doom_on_js-dos/" allowfullscreen></iframe>
            <p><a href="/" style="color: #0f0;">Voltar para o Início</a></p>
        </body>
        </html>
    '''

if __name__ == "__main__":
    app.run(debug=True)
