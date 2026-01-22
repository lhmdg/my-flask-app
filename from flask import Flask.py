from flask import Flask

app = Flask(de Guzman)

@app.route("/")
def home():
    return "Hello, Lastlie!"

if __name__ == "__main__":
    app.run(debug=True)
