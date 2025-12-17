from pyscript import display, document

def general_weighted_average(e):
    document.getElementById("output").innerHTML = ""

    first = document.getElementById("first_name").value
    last = document.getElementById("last_name").value

    grades = [
        float(document.getElementById("science").value),
        float(document.getElementById("math").value),
        float(document.getElementById("english").value),
        float(document.getElementById("filipino").value),
        float(document.getElementById("ict").value),
        float(document.getElementById("pe").value)
    ]

    units = [5, 5, 5, 3, 2, 1]
    gwa = sum(g * u for g, u in zip(grades, units)) / sum(units)

    display(f"Name: {first} {last}", target="student_info")
    display(f"Your GWA is {gwa:.2f}", target="output")

