from datetime import date
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def build_birthday_square(day, month, year):
    """Generate the birthday magic square using the user's exact formula.

    DD = day, MM = month, CC = first two year digits, YY = last two year digits.
    """
    dd = day
    mm = month
    cc = year // 100
    yy = year % 100

    return [
        [dd,       mm,       cc,       yy],
        [yy + 1,   cc - 1,   mm - 3,   dd + 3],
        [mm - 2,   dd + 2,   yy + 2,   cc - 2],
        [cc + 1,   yy - 1,   dd + 1,   mm - 1],
    ]

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/magic-square")
def magic_square():
    data = request.get_json(silent=True) or {}

    try:
        day = int(data.get("day", ""))
        month = int(data.get("month", ""))
        year = int(data.get("year", ""))

        # Validate an actual calendar date.
        date(year, month, day)

        if year < 1000 or year > 9999:
            raise ValueError("Please enter a four-digit year.")

        square = build_birthday_square(day, month, year)
        magic_sum = sum(square[0])

        return jsonify({
            "success": True,
            "square": square,
            "magic_sum": magic_sum,
            "message": "Your birthday magic square is ready!"
        })

    except (TypeError, ValueError):
        return jsonify({
            "success": False,
            "error": "Enter a valid date of birth (DD, MM and a four-digit YYYY)."
        }), 400

if __name__ == "__main__":
    app.run(debug=True)
