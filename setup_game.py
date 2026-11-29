
"""
This file contains the functions that setup the game: creating a grid, placing
rocks and ships. You will need to finish these functions.

Do not change the function definitions, only the function bodies. You may add
additional functions if you wish.
"""

# enter any imports you feel are relevant here
import random

def create_grid(size):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I first define the grid as an empty list before using two nested for loops to populate it
    The first loop generates rows by appending an empty list to the grid for every Y coordinate
    The second loop runs through each row and appends "." for every X coordinate, effectively creating an empty tile
    Both loops use size to determine how many times they should run - therefore creating a square grid
    Finally I return the completed grid

    I've added parameter and return types to the docstrings of each function.
    Leave these bits alone, they tell you what types you can expect. If you'd
    like to read more about them:
    https://sphinx-rtd-tutorial.readthedocs.io/en/latest/docstrings.html
    :param size: the size of a side of the square grid
    :type size: int
    :return: a two-dimensional list representing the game grid
    :rtype: list
    """

    # put your code here:

    # defines the grid as a list
    grid = []

    # runs a loop to generate rows (each row can effectively be considered a Y coordinate) with the number of cycles depending on the integer value: size
    for Y in range(size):

        # appends a list to the grid list, effectively generates a row / Y coordinate
        grid.append([])

        # runs a loop to generate columns (each column can effectively be considered an X coordinate) with the number of cycles depending on the integer value: size
        for X in range(size):

            # appends a full stop to the Y list, effectively generates a column / X coordinate
            grid[Y].append(".")

    # returns the grid to main:
    return grid


def add_rocks(grid, difficulty):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I first define a variable to keep track of how many rocks have been placed before using a while loop to continuously attempt to place them until the required amount has been reached
    I use two nested for loops to run through every row and every item within each row, effectively checking every tile in the grid
    For each tile, I check whether it is empty and use random.randint to give it a 1 in 10 chance of becoming a rock
    If both conditions are met I replace the tile with "*" and increase the rock counter by 1
    I then check whether the number of rocks has reached 15 minus the difficulty and return the updated grid if it has

    :param grid: A 2D list that represents the game board
    :type grid: list
    :param difficulty: The game difficulty
    :type difficulty: int
    :return: The updated 2D game board
    :rtype: list
    """

    # put your code here:

    # defines a variable to keep track of the number of rocks that have been placed in the grid
    RockCount = 0

    # continuously runs the loops until the required number of rocks has been placed and the grid is returned
    while True:

        # runs through every row in the grid using its length to determine how many Y coordinates need to be checked
        for Y in range(len(grid)):

            # runs through every item within the current row, effectively checking every X coordinate within that Y coordinate
            for X in range(len(grid[Y])):

                # checks whether the current tile is empty and whether a randomly generated integer between 1 and 10 is equal to 1
                # this effectively gives each empty tile a 10% chance of becoming a rock every time it is checked
                if grid[Y][X] == "." and random.randint(1, 10) == 1:

                    # replaces the empty tile with "*" to represent a rock and increases the rock counter by 1
                    grid[Y][X] = "*"
                    RockCount += 1

                    # checks whether the number of rocks placed has reached the required amount, which is calculated using 15 minus the difficulty
                    # the function stops placing rocks once this condition has been met
                    if RockCount >= (15 - difficulty):

                        # returns the updated grid
                        return grid


def place_player(grid):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I use a while loop containing two nested for loops to continuously run through every tile in the grid until a suitable position for the player has been found
    For each tile I first check whether it is empty and then use random.randint to give it a 1 in 10 chance of being selected
    If both conditions are met I replace the tile with "M" to represent the merchant ship and store its Y and X coordinates in a list
    Finally I return both the updated grid and the player's position

    :param grid: The 2D gameboard
    :type grid: list
    :return: The updated 2D gameboard, and player position.
    :rtype: list, tuple
    """

    # your code for placing the player here

    # continuously attempts to place the player until a suitable empty tile is found and selected
    while True:

        # runs through every row in the grid using its length to determine the number of Y coordinates
        for Y in range(len(grid)):

            # runs through every item within the current row, effectively checking every X coordinate within that Y coordinate
            for X in range(len(grid[Y])):

                # checks whether the current tile is empty and whether a randomly generated integer between 1 and 10 is equal to 1
                # this gives each empty tile a 10% chance of being selected as the player's starting position whenever it is checked
                if grid[Y][X] == "." and random.randint(1, 10) == 1:

                    # replaces the selected empty tile with "M" to represent the player's merchant ship
                    grid[Y][X] = "M"

                    # stores the coordinates of the selected tile in a list, with Y referring to the row and X referring to the column
                    player_position = [Y, X]

                    # returns two values, the updated grid and the player_position:
                    return grid, player_position


def place_enemy(grid):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I use a while loop containing two nested for loops to continuously run through every tile in the grid until a suitable position for the enemy has been found
    Similar to the player placement function, I check whether each tile is empty and use random.randint to give it a 1 in 10 chance of being selected
    If both conditions are met, I replace the tile with "P" to represent the pirate ship and store its Y and X coordinates in a list
    Finally I return both the updated grid and the enemy's position

    :param grid: The 2D gameboard
    :type grid: list
    :return: The updated 2D gameboard, and enemy position.
    :rtype: list, tuple
    """

    # your code for placing the enemy here

    # continuously attempts to place the enemy until a suitable empty tile is found and selected
    while True:

        # runs through every row in the grid using its length to determine the number of Y coordinates
        for Y in range(len(grid)):

            # runs through every item within the current row, effectively checking every X coordinate within that Y coordinate
            for X in range(len(grid[Y])):

                # checks whether the current tile is empty and whether a randomly generated integer between 1 and 10 is equal to 1
                # this effectively gives each empty tile a 10% chance of being selected as the enemy's starting position whenever it is checked
                if grid[Y][X] == "." and random.randint(1, 10) == 1:

                    # replaces the selected empty tile with "P" to represent the pirate ship
                    grid[Y][X] = "P"

                    # stores the coordinates of the selected tile in a list, with Y referring to the row and X referring to the column
                    enemy_position = [Y, X]

                    # returns two values, the updated grid and the enemy_position:
                    return grid, enemy_position
