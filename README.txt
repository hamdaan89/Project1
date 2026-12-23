RAMANUJAN BIRTHDAY MAGIC SQUARE - RUN INSTRUCTIONS
=================================================

1. Install Python 3.10 or later.
2. Open this project folder in VS Code.
3. Open the terminal in this folder.
4. (Recommended) Create and activate a virtual environment:

   Windows:
   py -m venv venv
   venv\Scripts\activate

   macOS/Linux:
   python3 -m venv venv
   source venv/bin/activate

5. Install Flask:

   pip install -r requirements.txt

6. Start the application:

   python app.py

7. Open this address in your browser:

   http://127.0.0.1:5000

HOW IT WORKS
------------
HTML creates the form and result area.
CSS styles the page and the 4x4 square.
JavaScript sends the entered date to the Flask backend.
Python validates the date and generates the square.

The formula uses:
DD = day, MM = month, CC = first two digits of YYYY,
YY = last two digits of YYYY

DD       MM       CC       YY
YY+1     CC-1     MM-3     DD+3
MM-2     DD+2     YY+2     CC-2
CC+1     YY-1     DD+1     MM-1

All four rows, all four columns, and both main diagonals have
the same sum.

This is a birthday-based magic square inspired by Ramanujan's
birthday square; it is not the exact historical arrangement
of Ramanujan's original square.
