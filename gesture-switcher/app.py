from flask import Flask, Response
import subprocess

app = Flask(__name__)

@app.route('/')
def home():
    return Response("Flask App is Running!", mimetype='text/plain')

@app.route('/start')
def start_recognition():
    subprocess.Popen(["python", "recognizer.py"])
    return Response("Gesture Recognition Started!", mimetype='text/plain')

if __name__ == '__main__':
    app.run(debug=True)
