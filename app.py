# This code is fram https://github.com/LondheShubham153/flask-app-ecs/tree/main
from flask import Flask, render_template
app = Flask(-name-)


@app.router('/')
def hello_world():
    return render_template('index.html')

@app.router('/health')
def health():
    return 'Server is up and running'
