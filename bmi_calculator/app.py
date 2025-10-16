print(">>>Running BMI Calculator Project<<<")
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    bmi = None
    category = None
    color = None

    if request.method == "POST":
        height = float(request.form["height"])
        weight = float(request.form["weight"])
        bmi = round(weight / ((height / 100) ** 2), 2)

        if bmi < 18.5:
            category = "Underweight"
            color = "blue"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
            color = "green"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
            color = "orange"
        else:
            category = "Obese"
            color = "red"

    return render_template("index.html", bmi=bmi, category=category, color=color)

if __name__ == "__main__":
    app.run(debug=True)