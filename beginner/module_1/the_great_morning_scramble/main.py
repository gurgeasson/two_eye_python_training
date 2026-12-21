'''The Great Morning Scramble!'''

from data_store import locations_and_outcomes

def assemble_question(locations):
    count = 0
    number_of_locations = len(locations)
    question = "Where do you want to look?\n"
    help_text = "Type "
    for location in locations:
        count += 1
        if location == count:
            question += f"{count}. Check {locations[location][0]}\n"
            if count < number_of_locations:
                help_text += f"{count}, "
            elif count == number_of_locations:
                help_text += f"or {count}: "
        else:
            print("formatting of locations.py is not correct!")
    question += help_text
    return question

def search_location(location):
    if location in locations_and_outcomes:
        print("\n" *10)
        print(locations_and_outcomes[location][1])
        return locations_and_outcomes[location][2]
    else:
        print("\n" *10)
        print("not a valid option")
        return False

count = 0

while True:
    if count == 3:
        print("\n" *10)
        print("too late, now you're late... probably best that you call in sick")
        break    
    elif count == 0:
        print("You're late from work and your door key has vanished into thin air!")
    else:
        print("You're still late, hurry up, you don't have much time left")
    
    if search_location(int(input(assemble_question(locations_and_outcomes)))):
        print("Congrats, you've found the key. you should be on time to work today... though before you go out the door. Where are your pants?")
        break

    count += 1
