
"""
This file contains the function calls to execute the game.
This should be the only place you have code outside of functions, and the more
code within functions the better. You should call the functions defined in the
other modules (setup_game, player_actions, enemy_actions). You are free to
define additional functions and modules if needed, but these should be in
addition to existing functions, rather than replacements.

Note: to call functions from other modules, you need to
include the module name; e.g. setup_game.create_grid()
"""

# imports the functions from the other modules so that they can be called here without having to repeatedly specify their module names
from setup_game import *
from input_output import *
from player_actions import *
from enemy_actions import *

# add any other imports you feel are relevant here
from time import *
from player_object import *
from skills_handler import *

# defines the size of the grid as 10, therefore the grid will contain 10 rows and 10 columns
size = 10

# initially defines difficulty as None since the player has not selected a difficulty yet
difficulty = None

# determines whether the additional skills system should be enabled during the game
SkillsEnabled = False



# checks whether this file is being executed directly rather than imported by another file
# this prevents the main game loop from automatically running if this file is imported elsewhere
if __name__ == "__main__":

    # this is where the code should go that runs the game.
    # you can leave the following line in or take it out, up to you:

    # defines a variable to determine whether the game should continue running
    # this is separate from MatchRunning since the player may want to start another match after winning or losing
    GameRunning = True

    # continuously runs the game while GameRunning is True, allowing the player to play multiple matches
    while GameRunning:

        # defines a separate variable to control the current match, which will become False when either the player or pirates are defeated
        MatchRunning = True

        # prints the game's title before the match begins
        print("PIRATES!\n")



        # continuously asks the player to select a difficulty until a valid value has been entered
        # since difficulty is initially None, the loop will run until it is assigned a valid integer
        while not difficulty:

            # asks the player to enter a difficulty, storing their input as a string
            Selection = input("Difficulty (1-10): ")

            # checks whether the input contains only digits and whether its integer value is between 1 and 10
            # range excludes its ending value hence why I use 11 rather than 10
            if Selection.isdigit() and int(Selection) in range(1, 11):

                # converts the selected difficulty into an integer and stores it for use when generating the grid
                difficulty = int(Selection)
                print()

            else:
                # prints an error message if the input is not a valid difficulty, allowing the player to try again
                print("Invalid difficulty!\n")



        # calls create_grid from setup_game to generate an empty square grid using the previously defined size
        grid = create_grid(size)

        # calls add_rocks to populate the grid with rocks, passing the selected difficulty to determine how many should be generated
        grid = add_rocks(grid, difficulty)

        # places the merchant ship on an empty tile and stores both the updated grid and its starting coordinates
        grid, player_position = place_player(grid)

        # similarly places the pirate ship on an empty tile and stores both the updated grid and its starting coordinates
        grid, enemy_position = place_enemy(grid)

        # initially defines the proposed player position as False since the player has not attempted to move yet
        new_player_position = False



        # checks whether skills are enabled before creating the player's ship object
        # the ship object is used by the skills system to handle the player's available abilities
        if SkillsEnabled:
            Ship = ShipHandler()



        # continuously runs the current match until either the merchant ship is captured or the pirate ship is destroyed
        while MatchRunning:

            # resets the player's available moves to 1 at the start of every turn
            PlayerMoves = 1

            # initially assumes the player is not concealed from the pirates
            PlayerConcealed = False



            # checks whether skills are enabled before allowing the player to use them
            if SkillsEnabled:

                # prints the current grid so that the player can see the positions of the ships and rocks before choosing a skill
                print_grid(grid)

                # calls SkillsHandler and passes the ship object along with the player's current number of moves and concealment state
                # the function returns the updated states depending on which skill the player chooses to use
                PlayerStates = SkillsHandler(Ship, [PlayerMoves, PlayerConcealed])

                # updates the number of moves available to the player using the first item returned by SkillsHandler
                PlayerMoves = PlayerStates[0]

                # updates the player's concealment state using the second item returned by SkillsHandler
                PlayerConcealed = PlayerStates[1]



            # continuously allows the player to move while they have more than 0 moves remaining
            # normally this runs once but certain skills may increase the number of available moves
            while PlayerMoves > 0:

                # prints the current grid so that the player can see where their ship is before selecting a direction
                print_grid(grid)

                # calls get_user_direction to ask the player which direction they want to move in
                # the function only returns once a valid direction has been entered
                direction = get_user_direction()

                # calculates the proposed new position using the player's current coordinates, chosen direction, grid and size
                # the function also checks whether the proposed tile is empty and therefore whether the movement is valid
                new_player_position = get_new_player_position(player_position, direction, grid, size)

                # checks whether a valid new position was returned before attempting to move the player
                # if the movement was invalid, the player can choose another direction without using a move
                if new_player_position:

                    # PLAYERS TURN

                    # calls move_player to move the merchant ship to the proposed position
                    # updates both the player's coordinates and the grid to reflect the movement
                    player_position, grid = move_player(grid, player_position, new_player_position)

                    # resets the proposed position to False since the movement has already been completed
                    new_player_position = False

                    # checks whether the player is within the pirate ship's capture range after moving
                    # has_caught_player returns True if the player is within the 3x3 area surrounding the pirate ship
                    if has_caught_player(enemy_position, player_position) == True:

                        # ends the current match since the merchant ship has been captured
                        MatchRunning = False

                        # changes the player's current tile to "X" to represent the captured merchant ship
                        grid = kill_player(grid, player_position)

                        # prints the updated grid followed by a message explaining why the match ended
                        print_grid(grid)
                        print("\nYour ship has been captured!")

                        # asks whether the player wants to play another match
                        # converts the input to uppercase so that both Y and y are accepted
                        if input("\nPlay again? (Y/N): ").upper() != "Y":

                            # ends the main game loop if the player enters anything other than Y
                            GameRunning = False

                    # decreases the player's remaining moves by 1 after successfully moving
                    # if the player still has moves remaining, the loop will allow them to move again
                    PlayerMoves -= 1



            # ENEMIES TURN

            # checks whether the player is concealed before allowing the pirate ship to move
            # a concealed player prevents the pirates from taking their normal turn
            if PlayerConcealed == False:

                # calculates the pirate ship's proposed new position based on the player's current coordinates
                # the enemy will attempt to move towards the player by changing its X and Y coordinates
                new_enemy_position = get_new_enemy_position(enemy_position, player_position)

                # checks whether the pirate ship's proposed position contains a rock represented by "*"
                # if the pirates move into a rock, their ship is destroyed and the player wins
                if grid[new_enemy_position[0]][new_enemy_position[1]] == "*":

                    # ends the current match since the pirate ship has been destroyed
                    MatchRunning = False

                    # calls kill_enemy to replace the pirate ship's proposed position with wreckage represented by "W"
                    # also removes the pirate ship from its previous position
                    grid = kill_enemy(grid, enemy_position, new_enemy_position)

                    # prints the updated grid so that the player can see the destroyed pirate ship
                    print_grid(grid)
                    print("\nThe pirates are defeated!")

                    # asks whether the player wants to play another match
                    # any input other than Y will cause the main game loop to stop
                    if input("\nPlay again? (Y/N): ").upper() != "Y":
                        GameRunning = False

                else:
                    # if the proposed tile does not contain a rock, moves the pirate ship towards the player
                    # updates both the enemy's coordinates and the grid to reflect the movement
                    enemy_position, grid = move_enemy(grid, enemy_position, new_enemy_position)

                    # checks whether the player is now within the pirate ship's capture range after the enemy has moved
                    if has_caught_player(enemy_position, player_position) == True:

                        # ends the current match since the pirates have successfully captured the player
                        MatchRunning = False

                        # replaces the player's current tile with "X" to represent the captured merchant ship
                        grid = kill_player(grid, player_position)

                        # prints the updated grid along with a message explaining why the player lost
                        print_grid(grid)
                        print("\nYour ship has been captured!")

                        # asks whether the player wants to start another match
                        # if their input is not Y, sets GameRunning to False to end the game
                        if input("\nPlay again? (Y/N): ").upper() != "Y":
                            GameRunning = False

            else:
                # if the player is concealed, the pirate ship does not move and a message is printed instead
                print("The pirates can not see you!")

                # resets the concealment state after the pirates have skipped their turn
                # this means concealment must be activated again on a later turn if the player wants to remain hidden
                PlayerConcealed = False

    # before you start on part 1B, you could also use this file for testing
    # the functions you have built if you wish. For example:
    # grid = setup_game.create_grid(10)
    # input_output.print_grid(grid)
    # But make sure you remove any test code when you come to put the whole game
    # together :-)