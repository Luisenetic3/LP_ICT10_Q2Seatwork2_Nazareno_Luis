from pyscript import document, display
def Calculate(e):
    fname = document.getElementById("Fname").value
    lname = document.getElementById("Lname").value
    science = int(document.getElementById("science").value)
    math = int(document.getElementById("Math").value)
    english = int(document.getElementById("English").value)
    ict = int(document.getElementById("ICT").value)
    fil = int(document.getElementById("Filipino").value)
    pe = int(document.getElementById("PE").value)


    equation = (science + math + english + ict + fil + pe) / 6
    averagegrade = round(equation, 2)

    display(f"Name: {fname} {lname}", target="name", append=False)
    display(f"Science: {science}", target="grades", append=False)
    display(f"Math: {math}", target="grades")
    display(f"English: {english}", target="grades")
    display(f"ICT: {ict}", target="grades")
    display(f"Filipino: {fil}", target="grades")
    display(f"PE: {pe}", target="grades")
    display(f"Your general weighted average is {averagegrade}", target="average", append=False)