from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Azure Web App (Python)!"

if __name__ == '__mehdi__':
    app.run(host='0.0.0.0', port=8000)
