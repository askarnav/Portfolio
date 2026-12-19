from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def portfolio():
    return render_template("index.html")



if __name__ == "__main__":
    app.run()

    #https://github.com/askarnav/breakout/archive/refs/tags/v1.0.0.zip