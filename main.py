from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def portfolio():
    return render_template("index.html")

@app.route('/pybughelper')
def docs():
    return render_template('docs.html')



if __name__ == "__main__":
    app.run()

