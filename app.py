from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sql")
def sql():
    return render_template("sql.html")

@app.route("/python")
def python():
    return render_template("python.html")

@app.route("/about")
def about():
    return render_template("about.html")

# Start the Flask server
if __name__ == "__main__":
    app.run(debug=True)