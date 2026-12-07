
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Marks Calculator</title>
    <style>
        body {
            font-family: Arial;
            background: #101827;
            color: white;
            text-align: center;
            padding: 40px;
        }

        .container {
            background: #1e293b;
            padding: 30px;
            width: 400px;
            margin: auto;
            border-radius: 12px;
        }

        input {
            width: 90%;
            padding: 10px;
            margin: 8px;
            border-radius: 5px;
            border: none;
        }

        button {
            background: #0ea5e9;
            color: white;
            padding: 12px 25px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }

        .result {
            background: #334155;
            padding: 15px;
            margin-top: 20px;
            border-radius: 8px;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Student Marks Calculator</h1>

    <form method="POST">

        <input name="student" placeholder="Student Name" required>

        <input name="math" type="number" min="0" max="100"
               placeholder="Mathematics Marks" required>

        <input name="science" type="number" min="0" max="100"
               placeholder="Science Marks" required>

        <input name="english" type="number" min="0" max="100"
               placeholder="English Marks" required>

        <input name="computer" type="number" min="0" max="100"
               placeholder="Computer Marks" required>

        <input name="social" type="number" min="0" max="100"
               placeholder="Social Science Marks" required>

        <br><br>

        <button type="submit">Calculate Result</button>

    </form>

    {% if result %}

    <div class="result">

        <h2>Student Report</h2>

        <p>Student Name: {{ result.name }}</p>

        <p>Mathematics: {{ result.marks[0] }}</p>
        <p>Science: {{ result.marks[1] }}</p>
        <p>English: {{ result.marks[2] }}</p>
        <p>Computer: {{ result.marks[3] }}</p>
        <p>Social Science: {{ result.marks[4] }}</p>

        <hr>

        <h3>Total Marks: {{ result.total }}</h3>

        <h3>Average: {{ result.average }}</h3>

        <h3>Grade: {{ result.grade }}</h3>

    </div>

    {% endif %}

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        name = request.form["student"]

        marks = [
            int(request.form["math"]),
            int(request.form["science"]),
            int(request.form["english"]),
            int(request.form["computer"]),
            int(request.form["social"])
        ]

        if any(mark < 0 or mark > 100 for mark in marks):
            return "Marks must be between 0 and 100", 400

        total = sum(marks)
        average = round(total / 5, 2)

        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "F"

        result = {
            "name": name,
            "marks": marks,
            "total": total,
            "average": average,
            "grade": grade
        }

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

