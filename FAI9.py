#!/usr/bin/env python
# coding: utf-8

# In[ ]:


wumpus = [
    ["Save", "Breeze", "PIT", "Breeze"],
    ["Smell", "Save", "Breeze", "Save"],
    ["WUMPUS", "GOLD", "PIT", "Breeze"],
    ["Smell", "Save", "Breeze", "PIT"]
]

row = 0
column = 0
arrow = True
player = True
score = 0

while player:

    choice = input(
        "Press u to move up\n"
        "Press d to move down\n"
        "Press l to move left\n"
        "Press r to move right\n"
    )

    if choice == "u":
        if row != 0:
            row -= 1
        else:
            print("Move denied")

    elif choice == "d":
        if row != 3:
            row += 1
        else:
            print("Move denied")

    elif choice == "l":
        if column != 0:
            column -= 1
        else:
            print("Move denied")

    elif choice == "r":
        if column != 3:
            column += 1
        else:
            print("Move denied")

    else:
        print("Move denied")

    print("Current location:", wumpus[row][column], "\n")

    if wumpus[row][column] == "Smell" and arrow != False:

        arrow_choice = input(
            "Do you want to throw an arrow?\n"
            "Press y to throw\n"
            "Press n to save your arrow\n"
        )

        if arrow_choice == "y":

            arrow_throw = input(
                "Press u to throw up\n"
                "Press d to throw down\n"
                "Press l to throw left\n"
                "Press r to throw right\n"
            )

            if arrow_throw == "u":
                if row > 0 and wumpus[row-1][column] == "WUMPUS":
                    print("Wumpus killed!")
                    score += 1000
                    print("Score:", score)
                    wumpus[row-1][column] = "Save"
                    wumpus[1][0] = "Save"
                    wumpus[3][0] = "Save"
                else:
                    print("Arrow wasted...")
                    score -= 10
                    print("Score:", score)

            elif arrow_throw == "d":
                if row < 3 and wumpus[row+1][column] == "WUMPUS":
                    print("Wumpus killed!")
                    score += 1000
                    print("Score:", score)
                    wumpus[row+1][column] = "Save"
                    wumpus[1][0] = "Save"
                    wumpus[3][0] = "Save"
                else:
                    print("Arrow wasted...")
                    score -= 10
                    print("Score:", score)

            elif arrow_throw == "l":
                if column > 0 and wumpus[row][column-1] == "WUMPUS":
                    print("Wumpus killed!")
                    score += 1000
                    print("Score:", score)
                    wumpus[row][column-1] = "Save"
                    wumpus[1][0] = "Save"
                    wumpus[3][0] = "Save"
                else:
                    print("Arrow wasted...")
                    score -= 10
                    print("Score:", score)

            elif arrow_throw == "r":
                if column < 3 and wumpus[row][column+1] == "WUMPUS":
                    print("Wumpus killed!")
                    score += 1000
                    print("Score:", score)
                    wumpus[row][column+1] = "Save"
                    wumpus[1][0] = "Save"
                    wumpus[3][0] = "Save"
                else:
                    print("Arrow wasted...")
                    score -= 10
                    print("Score:", score)

            arrow = False

    if wumpus[row][column] == "WUMPUS":
        score -= 1000
        print("\nWumpus here!!\nYou Die")
        print("And your score is:", score, "\n")
        break

    if wumpus[row][column] == "GOLD":
        score += 1000
        print("GOLD FOUND! You won...")
        print("Your score is:", score, "\n")
        break

    if wumpus[row][column] == "PIT":
        score -= 1000
        print("Ahhhhh!!!\nYou fell in pit.")
        print("And your score is:", score, "\n")
        break


# In[1]:


wumpus = [
    ["Save", "Breeze", "PIT", "Breeze"],
    ["Smell", "Save", "Breeze", "Save"],
    ["WUMPUS", "GOLD", "PIT", "Breeze"],
    ["Smell", "Save", "Breeze", "PIT"]
]

row = 0
column = 0
arrow = True
player = True
score = 0

while player:

    choice = input(
        "Press u to move up\n"
        "Press d to move down\n"
        "Press l to move left\n"
        "Press r to move right\n"
    )

    if choice == "u":
        if row != 0:
            row -= 1
        else:
            print("Move denied")

    elif choice == "d":
        if row != 3:
            row += 1
        else:
            print("Move denied")

    elif choice == "l":
        if column != 0:
            column -= 1
        else:
            print("Move denied")

    elif choice == "r":
        if column != 3:
            column += 1
        else:
            print("Move denied")

    else:
        print("Move denied")

    print("Current location:", wumpus[row][column], "\n")

    if wumpus[row][column] == "Smell" and arrow != False:

        arrow_choice = input(
            "Do you want to throw an arrow?\n"
            "Press y to throw\n"
            "Press n to save your arrow\n"
        )

        if arrow_choice == "y":

            arrow_throw = input(
                "Press u to throw up\n"
                "Press d to throw down\n"
                "Press l to throw left\n"
                "Press r to throw right\n"
            )

            if arrow_throw == "u":
                if row > 0 and wumpus[row-1][column] == "WUMPUS":
                    print("Wumpus killed!")
                    score += 1000
                    print("Score:", score)
                    wumpus[row-1][column] = "Save"
                    wumpus[1][0] = "Save"
                    wumpus[3][0] = "Save"
                else:
                    print("Arrow wasted...")
                    score -= 10
                    print("Score:", score)

            elif arrow_throw == "d":
                if row < 3 and wumpus[row+1][column] == "WUMPUS":
                    print("Wumpus killed!")
                    score += 1000
                    print("Score:", score)
                    wumpus[row+1][column] = "Save"
                    wumpus[1][0] = "Save"
                    wumpus[3][0] = "Save"
                else:
                    print("Arrow wasted...")
                    score -= 10
                    print("Score:", score)

            elif arrow_throw == "l":
                if column > 0 and wumpus[row][column-1] == "WUMPUS":
                    print("Wumpus killed!")
                    score += 1000
                    print("Score:", score)
                    wumpus[row][column-1] = "Save"
                    wumpus[1][0] = "Save"
                    wumpus[3][0] = "Save"
                else:
                    print("Arrow wasted...")
                    score -= 10
                    print("Score:", score)

            elif arrow_throw == "r":
                if column < 3 and wumpus[row][column+1] == "WUMPUS":
                    print("Wumpus killed!")
                    score += 1000
                    print("Score:", score)
                    wumpus[row][column+1] = "Save"
                    wumpus[1][0] = "Save"
                    wumpus[3][0] = "Save"
                else:
                    print("Arrow wasted...")
                    score -= 10
                    print("Score:", score)

            arrow = False

    if wumpus[row][column] == "WUMPUS":
        score -= 1000
        print("\nWumpus here!!\nYou Die")
        print("And your score is:", score, "\n")
        break

    if wumpus[row][column] == "GOLD":
        score += 1000
        print("GOLD FOUND! You won...")
        print("Your score is:", score, "\n")
        break

    if wumpus[row][column] == "PIT":
        score -= 1000
        print("Ahhhhh!!!\nYou fell in pit.")
        print("And your score is:", score, "\n")
        break


# In[ ]:




