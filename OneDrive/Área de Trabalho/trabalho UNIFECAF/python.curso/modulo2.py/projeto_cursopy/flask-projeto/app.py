from flask import Flask        # linha 1 - F maiúsculo

app = Flask(__name__)          # linha 3 - F maiúsculo

@app.route("/")

def hello_world():
    return "Hello World!"

if __name__ == "__main__":
    app.run(debug=True)