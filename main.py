
from pyscript import document

def calculate_gwa(e):
    document.getElementById("output").innerHTML = ""

    science = float(document.getElementById("science").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)

    gwa = (science + math + english + filipino + ict + pe) / 6

    if gwa >= 75:
        result = "PASSED"
    else:
        result = "FAILED"

    document.getElementById("output").innerHTML = f"GWA: {gwa:.2f} - {result}"
