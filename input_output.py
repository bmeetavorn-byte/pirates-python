
"""
This file contains functions used for user input and outputting to the command
line.
"""


def print_grid(grid):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I first print the X coordinate indicators above the grid while leaving some space for the Y coordinate indicators
    I use enumerate to find the index of each item in the first row which effectively gives me the X coordinates
    I then run through every row using another enumerate to find its Y coordinate, printing this before running through each item in the row and printing it as a tile
    I also print borders to make the grid easier to read

    :param grid: The 2D gameboard
    :type grid: list
    :return: None
    """

    # your code for printing the grid here

    # creates a decorative section before the X coordinate indicators as the Y coordinate indicators take up some column space
    # specific: prints Y and | as Y will appear above the Y coordinate column and | will separate it from the x coordinate indicators
    print("Y |", end="")

    # uses the length of the first row of the grid to find out the number of X coordinate indicators needed and prints them by printing the index of each item it notices
    for X_Coordinate, X in enumerate(grid[0]):
        print(f"_{X_Coordinate}_", end="")
    print("|") # prints a border on the end of this row

    # runs through every row in the grid, a row is comparable to a Y coordinate hence why I use Y
    for Y_Coordinate, Y in enumerate(grid):
        # first prints the Y coordinate indicator along with a border for the actual grid
        print(Y_Coordinate, end=" |")

        # runs through every item in the row (Y), the items in each row make up columns which are effectively an X coordinate
        for X in Y:
            # X refers to the items in a Y row, therefore printing X prints the item - which is effectively a tile
            print(f" {X} ", end="")
        print("|") # prints a border on the end of this row
    print()


def get_user_direction():
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I first created a dictionary containing all the valid directions with
    their full names. I then use a while loop to continuously
    print the available directions and ask the player to enter one. The
    input is converted to uppercase so that lowercase inputs are also
    accepted. I then check whether the entered direction exists in the
    dictionary, returning it if it does, otherwise printing an error
    message and allowing the player to try again.

    :return: The direction the user chose (a single character string).
    :rtype: string
    """

    # your code here for getting the user direction

    # creates a dictionary of all the possible directions, the keys are the single character directions while the values are their full names
    directions = {
        "N": "North",
        "E": "East",
        "S": "South",
        "W": "West"
    }

    # continuously runs the code within the loop until a valid direction is entered and returned
    # this prevents the function from accepting invalid inputs and allows the player to try again
    while True:

        # first prints a heading before running through every key in the directions dictionary
        print("Directions:")
        for direction in directions:
            # direction refers to the key (eg N) while directions[direction] refers to its corresponding value (eg North)
            # therefore this prints both the single character direction and its full name for the player to choose from
            print(f"({direction}) {directions[direction]}")

        # asks the player to enter a direction and converts their input to uppercase
        # this means that entering a lowercase direction such as n will be treated the same as entering N
        playersdirection = input("Direction: ").upper()

        # checks if the direction the player entered exists as a key in the directions dictionary
        if playersdirection in directions:
            # prints two newlines to separate the direction selection from whatever gets printed next
            print("\n")

            # returns the direction the player entered as a single character string
            # returning also ends the function and therefore stops the while loop
            return playersdirection

        else:
            # if the direction does not exist in the dictionary, prints an error message
            # since nothing is returned, the while loop repeats and asks the player to enter another direction
            print("Invalid direction!\n")
