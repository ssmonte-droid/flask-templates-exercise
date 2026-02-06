from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html", title="Home")

@app.route("/about")
def about():
    return render_template("about.html", title="About")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        return render_template(
            "contact.html",
            title="Contact",
            name=name,
            email=email
        )
    return render_template("contact.html", title="Contact")

if __name__ == "__main__":
    app.run(debug=True)