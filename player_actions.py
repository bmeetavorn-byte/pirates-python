"""
This file contains the functions related to the player's merchant ship.

Do not change the function definitions, only the function bodies. You may add
additional functions if you wish.
"""

# enter any imports you feel are relevant here


def get_new_player_position(player_position, direction, grid, size):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I first created a dictionary containing all the possible directions along with how much each direction should change the player's coordinates
    I then calculate the new position by adding these changes to the player's current coordinates
    I use modulo with the grid size so that moving beyond one edge of the grid will move the player to the opposite edge
    Finally I check whether the proposed position contains an empty tile represented by "." before returning it, otherwise printing an error message if the player cannot move there

    :param player_position: The player's current position
    :type player_position: tuple
    :param direction: The direction the player wants to move in (N/E/S/W)
    :type direction: string
    :param grid: The 2D game board
    :type grid: list
    :return: The player's updated position (tuple of two integers)
    :rtype: tuple
    """

    # your code to calculate the new position here

    # creates a dictionary containing the possible directions along with how much each direction should change the player's position
    # the first item refers to the Y coordinate (row) while the second refers to the X coordinate (column)
    # for example North decreases Y by 1 while East increases X by 1
    DirectionDictionary = {
        "N": [-1, 0],
        "E": [0, 1],
        "S": [1, 0],
        "W": [0, -1]}

    # calculates the proposed new position by adding the coordinate changes from the dictionary to the player's current coordinates
    # player_position[0] refers to Y while player_position[1] refers to X, hence why I use the corresponding items from the dictionary
    # modulo ensures that the coordinates remain within the grid by wrapping them around to the opposite edge if they exceed its boundaries
    NewPosition = [
        (player_position[0] + DirectionDictionary[direction][0]) % size,
        (player_position[1] + DirectionDictionary[direction][1]) % size
    ]

    # checks whether the proposed new position is an empty tile represented by "."
    # first accesses the row using the new Y coordinate then the item within that row using the new X coordinate
    if grid[NewPosition[0]][NewPosition[1]] == ".":
        # returns the proposed position if the tile is empty and therefore the player can move there
        return NewPosition
    else:
        # if the tile is not empty, prints an error message rather than returning the proposed position
        print("You cannot move there!\n")

    # you should finish off this function with a return statement returning the
    # merchant ship's proposed new position


def move_player(grid, player_position, new_player_position):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I first use the new position's coordinates to find the corresponding tile in the grid and replace it with "M" to represent the merchant ship
    I then use the player's previous coordinates to find the tile they moved from and replace it with "." to make it empty again
    Finally I return both the new player position and the updated grid so that the rest of the game can use them

    :param grid: The 2D gameboard
    :type grid: list
    :param old_player_position: the player's current position (two integers)
    :type old_player_position: tuple
    :param new_player_position: the new player position (tuple of 2 integers)
    :type new_player_position: tuple
    :return:
    """

    # your code to move the player here

    # finds the tile at the player's proposed new position and changes its value to "M" to represent the merchant ship
    # new_player_position[0] refers to the row (Y) while new_player_position[1] refers to the column (X)
    grid[new_player_position[0]][new_player_position[1]] = "M"

    # finds the tile at the player's previous position and changes its value to "." since the merchant ship has moved away from it
    # this prevents the merchant ship from appearing at both its previous and new positions
    grid[player_position[0]][player_position[1]] = "."

    # returns both the player's updated position and the modified grid
    # the grid is also modified directly since lists can be changed without creating a new one
    return new_player_position, grid


def kill_player(grid, player_position):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I use the player's current coordinates to find the tile containing their merchant ship in the grid
    I then replace the tile with "X" to represent the destroyed ship rather than removing it completely
    Finally I return the updated grid so that the destroyed ship can be displayed when the grid is next printed

    :param grid: The 2D gameboard
    :type grid: list
    :param old_player_position: the player's current position
    :type old_player_position: tuple
    :param new_player_position: the new player position
    :param new_player_position: tuple
    :return:
    """

    # your code to kill the player here

    # finds the tile containing the merchant ship using the player's current Y and X coordinates
    # changes its value to "X" which represents the destroyed merchant ship
    grid[player_position[0]][player_position[1]] = "X"

    # returns the modified grid so that the player's destroyed ship can be shown when the grid is printed
    return grid
