from pyscript import display, document

def submit_form(e):
    FirstName = document.getElementById("Fname").value
    LastName = document.getElementById("Lname").value

    grade7 = {"skibidi toilet", "skibidi toilet 2", "skibidi toilet 3"}
    grade8 = {"sigma", "sigma 2", "sigma 3"}
    grade9 = {"example", "example 2", "example 3"}
    grade10 = {"test", "test 2", "test 3"}

    allmembers = grade7|grade8|grade9|grade10 | {FirstName + " " + LastName}

    display(f"Club members: {', '.join(allmembers)}")
    document.getElementById("total-members").innerHTML = f"Total members: {len(allmembers)}"

def checkbutton(e):
    document.getElementById("result1").innerHTML = " "
    club_members = ["hope", "kind", "joy", "fairy", "glorp", "skib", "idi", "candidate name"]
    candidate_name = document.getElementById("candidatename").value
    candidate_checker = candidate_name.lower() in club_members
    result = [f"You, {candidate_name}, are not a member of the club.", 
              f"You, {candidate_name}, are a member of the club."]
    document.getElementById("result1").innerHTML = result[candidate_checker]

def element_checker(e):
    elements = {
    "H": ("hydrogen",1, 1.000),
    "He" : ("helium", 2, 4.0026),
    "Li" : ("lithium", 3, 6.94),
    "Be" : ("beryllium", 4, 9.0122),
    "B" : ("boron", 5, 10.81),
    "C" : ("carbon", 6, 12.01),
    "N" : ("nitrogen", 7, 14.01),
    "O" : ("oxygen", 8, 16.00),
    "F" : ("fluorine", 9, 19.00),
    "Ne" : ("neon", 10, 20.18),
    "Na" : ("sodium", 11, 22.99),
    "Mg" : ("magnesium", 12, 24.31),
    "Al" : ("aluminum", 13, 26.98),
    "Si" : ("silicon", 14, 28.09),
    "P" : ("phosphorus", 15, 30.97),
    "S" : ("sulfur", 16, 32.07),
    "Cl" : ("chlorine", 17, 35.45),
    "Ar" : ("argon", 18, 39.95),
    "K" : ("potassium", 19, 39.10),
    "Ca" : ("calcium", 20, 40.08),
    "Sc" : ("scandium", 21, 44.96),
    "Ti" : ("titanium", 22, 47.87),
    "V" : ("vanadium", 23, 50.94),
    "Cr" : ("chromium", 24, 51.99),
    "Mn" : ("manganese", 25, 54.94),
    "Fe" : ("iron", 26, 55.85),
    "Co" : ("cobalt", 27, 58.93),
    "Ni" : ("nickel", 28, 58.69),
    "Cu" : ("copper", 29, 63.55),
    "Zn" : ("zinc", 30, 65.38),
    "Ga" : ("gallium", 31, 69.72),
    "Ge" : ("germanium", 32, 72.63),
    "As" : ("arsenic", 33, 74.92),
    "Se" : ("selenium", 34, 78.97),
    "Br" : ("bromine", 35, 79.90),
    "Kr" : ("krypton", 36, 83.80),
    "Rb" : ("rubidium", 37, 85.47),
    "Sr" : ("strontium", 38, 87.62),
    }

    document.getElementById("result").innerHTML = " "
    elementname = document.getElementById('element_name').value.strip().title()
    elementdesc = elements.get(elementname, ("Element not found", "N/A", "N/A"))
    document.getElementById("result").innerHTML = f"""
    Symbol: {elementname}<br>
    Name: {elementdesc[0]}<br>
    Atomic Number: {elementdesc[1]}<br>
    Atomic Mass: {elementdesc[2]}<br>
    """