from flask import Flask

app = Flask(__name__)

@app.route("/")
def helloworld():
    return "Hello, hello, hello"

@app.route("/hussein")
def getdata():
    return "its me, its me, its me"

if __name__ == "__main__":
    app.run(debug=False, host='0.0.0.0', port=5000)
