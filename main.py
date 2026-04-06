from pyscript import display, document

class Classmate:
    def __init__(self, name, section, fav_subject):
        self.name = name
        self.section = section
        self.fav_subject = fav_subject

    def introduce(self):
        msg = "Hi! I am " + self.name + " from " + self.section + ". My favorite subject is " + self.fav_subject + "."
        display(msg, target="displayArea", append=True)

c1 = Classmate("Aaron", "Sapphire", "English")
c2 = Classmate("Harvey", "Topaz", "Science")
c3 = Classmate("James", "Ruby", "Social Studies")
c4 = Classmate("Wayne", "Emerald", "PE")
c5 = Classmate("Euan", "Sapphire", "Math")

classmates_list = [c1, c2, c3, c4, c5]

def add_classmate(e):
    n = document.getElementById("nameInput").value
    s = document.getElementById("sectionInput").value
    f = document.getElementById("subjectInput").value

    if n == "" or s == "" or f == "":
        document.getElementById("displayArea").innerHTML = "PLS ADD SOMETHING"
        return

    new_one = Classmate(n, s, f)
    
    global classmates_list
    classmates_list += [new_one]

    document.getElementById("nameInput").value = ""
    document.getElementById("sectionInput").value = ""
    document.getElementById("subjectInput").value = ""

def show_list(e):
    document.getElementById("displayArea").innerHTML = ""

    for person in classmates_list:
        person.introduce()