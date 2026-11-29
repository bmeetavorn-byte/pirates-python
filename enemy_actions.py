"""
This file contains the functions related to the player's merchant ship.

Do not change the function definitions, only the function bodies. You may add
additional functions if you wish.
"""

# enter any imports you feel are relevant here
import numpy


def get_new_enemy_position(enemy_position, player_position):
    """
    I've filled in this function for you, do not change it.
    This function computes the enemy's next position, based on where the player
    is. This doesn't actually move the enemy ship, just tells you where
    the enemy's next move should be.

    Note that it handles the positions as two integers, (row, column). i.e.
    down then across. If you have handled the coordinates differently in your
    code that's fine, but in your main code you may need to handle how you pass
    the positions to this function, and how you handle the results of this
    function. If you get it wrong you may see the pirates running away from the
    merchant ship :-)

    Also note: this code works whether you use a toroidal ("wraparound") grid
    or a bounded grid, but it may possibly affect the difficulty...

    :param enemy_position: The enemy's position (row, column)
    :param player_position: The player's position (row, column)
    :return: The enemy's updated position (row, column)
    :rtype: tuple
    """

    # \ just allows us to split a statement over two lines
    row = \
        enemy_position[0] + numpy.sign(player_position[0] - enemy_position[0])
    column = \
        enemy_position[1] + numpy.sign(player_position[1] - enemy_position[1])
    new_enemy_position = (row, column)

    return new_enemy_position


def has_caught_player(enemy_position, player_position):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I use two nested for loops to check all the coordinates surrounding the enemy ship, including the tile it is currently on
    The first loop runs through the Y coordinates from one above to one below the enemy while the second does the same for the X coordinates - this effectively checks a 3x3 area around the enemy
    I then compare each coordinate with the player's position and return True if they match, otherwise returning False after all the coordinates have been checked

    :param enemy_position:
    :param player_position:
    :return: whether the player is caught
    :rtype: bool
    """

    # your code here.

    # runs through the Y coordinates surrounding the enemy, starting one row above and ending one row below
    # range excludes its ending value hence why I add 2 rather than 1 to include the row below the enemy
    for Y in range(enemy_position[0]-1, enemy_position[0]+2):

        # for every Y coordinate, runs through the X coordinates from one column to the left to one column to the right
        # combining both loops effectively checks every tile within a 3x3 area surrounding the enemy, including its own position
        for X in range((enemy_position[1]-1), (enemy_position[1]+2)):

            # compares the player's position with the current coordinates being checked
            # if they match, the player is within the enemy's surrounding area and is therefore considered caught
            if player_position == [Y, X]:
                return True

    # if none of the coordinates match the player's position, returns False since the player has not been caught
    return False


def move_enemy(grid, enemy_position, new_enemy_position):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I first use the enemy's new position to find the corresponding tile in the grid and change it to "P" to represent the pirate ship
    I then use the enemy's previous position to find the tile it moved from and replace it with "." to make it empty again
    Finally I return both the new enemy position and the updated grid so that the rest of the game can use them

    :param grid: The 2D gameboard
    :type grid: list
    :param old_enemy_position: the enemy's current position (two integers)
    :type old_enemy_position: tuple
    :param new_enemy_position: the new enemy position (tuple of 2 integers)
    :type new_enemy_position: tuple
    :return:
    """

    # your code to move the pirates here

    # finds the tile at the enemy's proposed new position and changes its value to "P" to represent the pirate ship
    # new_enemy_position[0] refers to the Y coordinate (row) while new_enemy_position[1] refers to the X coordinate (column)
    grid[new_enemy_position[0]][new_enemy_position[1]] = "P"

    # finds the tile at the enemy's previous position and changes it to "." since the pirate ship has moved away from it
    # this prevents the pirate ship from appearing at both its previous and new positions
    grid[enemy_position[0]][enemy_position[1]] = "."

    # returns the enemy's new position along with the modified grid
    return new_enemy_position, grid


def kill_enemy(grid, enemy_position, new_enemy_position):
    """
    Check the proforma for instructions.

    Describe how you built the function here:

    I first use the enemy's new position to find the corresponding tile in the grid and replace it with "W" to represent the wreckage of the destroyed pirate ship
    I then use the enemy's previous position to find the tile it occupied before being destroyed and replace it with "." to make it empty again
    Finally I return the updated grid so that the wreckage can be displayed when the grid is printed

    :param grid: The 2D gameboard
    :type grid: list
    :param old_enemy_position: the enemy's current position (two integers)
    :type old_enemy_position: tuple
    :param new_enemy_position: the new enemy position (tuple of 2 integers)
    :type new_enemy_position: tuple
    :return:
    """

    # your code to sink the pirates here

    # finds the tile at the enemy's new position and changes its value to "W" to represent the wreckage of the destroyed pirate ship
    # the first coordinate selects the row while the second selects the item within that row
    grid[new_enemy_position[0]][new_enemy_position[1]] = "W"

    # finds the tile at the enemy's previous position and changes it to "." to remove the pirate ship from its original location
    # this means the wreckage will only appear at the enemy's new position rather than leaving another pirate ship behind
    grid[enemy_position[0]][enemy_position[1]] = "."

    # returns the modified grid so that the wreckage can be displayed when the grid is next printed
    return grid
