
# imports the ship classes from player_object so that they can be used to create the player's selected ship
from player_object import *

# creates a dictionary containing all the available ships
# the keys are the numbers the player enters to select a ship, while each value contains the corresponding ship class and its name
Ships = {
    1: [Destroyer, "Destroyer"],
    2: [Cruiser, "Cruiser"]}


def ShipHandler():

    # continuously asks the player to select a ship until a valid selection has been entered and returned
    while True:

        # prints a heading before displaying all the available ships
        print("Ships:")

        # runs through every key in the Ships dictionary, effectively checking every available ship
        for Item in Ships:

            # prints the key of the current ship along with its name
            # Ships[Item][1] refers to the second item in the corresponding list, which contains the ship's name
            print(f"{(Item)} {Ships[Item][1]}")

        # asks the player to enter the number corresponding to the ship they want to use
        Selection = input("Ship: ")

        # checks whether the input contains only digits and whether its integer value exists as a key in the Ships dictionary
        if Selection.isdigit() and int(Selection) in Ships:

            # converts the player's input from a string into an integer so that it can be used to access the dictionary
            Selection = int(Selection)

            # accesses the first item in the selected ship's list, which contains its class
            # the brackets at the end create an instance of this class, effectively creating the player's ship object
            Ship = Ships[Selection][0]()

            # accesses the second item in the selected ship's list, which contains its name
            PlayerShip = Ships[Selection][1]

            # prints a message confirming which ship the player has selected
            print(f"{PlayerShip} selected!\n")

            # returns the created ship object so that its attributes and skills can be accessed elsewhere
            # returning also ends the function and therefore stops the while loop
            return Ship

        else:
            # if the player's input is not a valid ship, prints an error message and allows them to try again
            print("Invalid ship!\n")


def SkillsHandler(Ship, PlayerStates):

    # retrieves the player's available moves from the first item in PlayerStates
    PlayerMoves = PlayerStates[0]

    # retrieves the player's concealment state from the second item in PlayerStates
    PlayerConcealed = PlayerStates[1]

    # continuously asks the player to select a skill until a valid selection has been entered and returned
    while True:

        # prints a heading before displaying all the available skills
        print("Skills:")

        # prints an additional option allowing the player to continue without activating a skill
        print("(0) No skill")

        # runs through every skill belonging to the selected ship using enumerate
        # enumerate provides both the index of each skill and the skill itself
        for Key, Skill in enumerate(Ship.Skills):

            # prints the skill's index plus 1 along with its name
            # I add 1 since enumerate starts counting from 0, which is already being used for the no skill option
            print(f"({Key+1}) {Skill}")

        # asks the player to enter the number corresponding to the skill they want to activate
        Selection = input("Skill: ")

        # checks whether the player's input contains only digits before attempting to convert it into an integer
        if Selection.isdigit():

            # converts the player's input into an integer and subtracts 1 to match the indexes used by the Skills list
            # this also means selecting 0 becomes -1, which is handled separately as the no skill option
            Selection = int(Selection) - 1

            # checks whether the selected index exists within the range of available skills belonging to the ship
            if Selection in range(len(Ship.Skills)):

                # retrieves the selected skill from the ship's Skills list using its index
                playerskill = Ship.Skills[Selection]

                # checks whether the selected skill is Engine boost and doubles the player's available moves if it is
                if playerskill == "Engine boost":
                    PlayerMoves *= 2

                # checks whether the selected skill is Heavy engine boost and triples the player's available moves if it is
                if playerskill == "Heavy engine boost":
                    PlayerMoves *= 3

                # checks whether the selected skill is Smoke generator and enables concealment if it is
                # this prevents the pirates from taking their normal turn when the main game loop checks the player's concealment state
                if playerskill == "Smoke generator":
                    PlayerConcealed = True

                # prints a message confirming which skill the player has activated
                print(f"{playerskill} activated!\n")

                # returns the player's updated number of moves and concealment state in a list
                # these values are then used by the main game loop to apply the effects of the selected skill
                return [PlayerMoves, PlayerConcealed]

            # checks whether the selection is -1, which corresponds to the player entering 0 for no skill
            elif Selection == -1:

                # prints a message confirming that the player has chosen not to activate a skill
                print("No skill selected\n")

                # returns the default player states, allowing one move and disabling concealment
                return [1, False]

            else:
                # if the selected number does not correspond to an available skill, prints an error message
                print("Invalid Skill!")

        else:
            # if the input does not contain only digits, prints an error message rather than attempting to convert it
            print("Invalid Skill!")

        # prints an empty line to separate the invalid selection message from the next list of skills
        print()