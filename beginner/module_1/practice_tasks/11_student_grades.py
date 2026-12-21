'''
Instructions

    1) Create an empty dictionary called students.
    2) Define a function called add_student that takes two arguments:
        name & info.
    3) Using dictionary notation, assign name & info as the new key : value
        pair to the existing students dictionary and print a message to show
        student has been added.
    4) Create dictionaries for individual students containing
        "grade" and "DOB".
'''
students = {}

def add_student (name, info):
    students[name] = info
    print (f"Student {name} added as\n{name} : {info}")

helema = {"grade": 88, "DOB": "01/01/1980"}
shane = {"grade": 100, "DOB": "02/01/2000"}
hekla = {"grade": 47, "DOB": "03/01/2013"}

add_student("Helema", helema)
add_student("Shane", shane)
add_student("Hekla", hekla)
