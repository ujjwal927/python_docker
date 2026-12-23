
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Hello Python</h1>
    <h2>v3</h2>
    <h3>This is python and deplyed using Docker CI/CD pipeline with jenkins.</h3>
    """

if __name__ =='__main__':
    app.run(host='0.0.0.0',port=80)
