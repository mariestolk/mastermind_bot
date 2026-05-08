from time import sleep
import random
import copy

class Controller:
    """Controller class is responsible for setting the gameSettings, updating the guessSet and user interaction.
    """    
    def __init__(self):
        pass

    def gameSettings(self):
        """Asks user to define game settings (number of pegs)

        Returns:
            _type_: _description_
        """        
        # Request user-input number of pegs.
        PEGS = input("Number of pegs? ")
        while PEGS.isnumeric() == False:
            sleep(0.8)
            print("Please enter an integer.")
            sleep(0.8)
            PEGS = input("Number of pegs? ")

        # Request user-input number of colors.
        COLORS = input("Number of colors? ")
        while COLORS.isnumeric() == False:
            sleep(0.8)
            print("Please enter an integer.")
            sleep(0.8)
            COLORS = input("Number of colors? ")

        # Request user-input number of colors.
        TURNS = input("How many turns? ")
        while TURNS.isnumeric() == False:
            sleep(0.8)
            print("Please enter an integer.")
            sleep(0.8)
            TURNS = input("How many turns? ")

        # Force PEGS, COLORS and TURNS to be integers, iso strings.
        PEGS = int(PEGS)
        COLORS = int(COLORS)
        TURNS = int(TURNS)

        return PEGS, COLORS, TURNS

    def askRightWrongPegs(self, pegs):
        """Asks user input after a guess is made to determine how many pegs were in
           the right place and how many were correct but in the wrong place.

        Args:
            pegs (int): number of pegs that the code consists of.

        Returns:
            right_place (int): number of pegs in correct position.
            wrong_place (int): number of pegs correct but in wrong position.

            NOTE: Returns -1, -1 if the game is won.
        """        

        right_place = input("How many pegs in the right place? ")
        while right_place.isnumeric() == False:
            sleep(0.8)
            print("\nPlease enter an integer.")
            sleep(0.8)
            right_place = input("\nHow many pegs in the right place? ")

        if int(right_place) == pegs:
            print ("\n\n\nYOU LOSE\n\n\n")
            return -1, -1
        else:
            # Ask how many pegs are right but in the wrong place:
            wrong_place = input("\nHow many pegs of the right color in the wrong place? ")
            while wrong_place.isnumeric() == False:
                sleep(0.8)
                print("\nPlease enter an integer.")
                sleep(0.8)
                wrong_place = input("\nHow many pegs of the right color in the wrong place? ")

            right_place = int(right_place)
            wrong_place = int(wrong_place)

            if right_place + wrong_place > pegs:
                print ("\nYou gave more pegs than are present in the code, please try again:\n")
                right_place, wrong_place = self.askRightWrongPegs(pegs)

            return int(right_place), int(wrong_place)

    def guessTurn(self, GuessSet):
        sleep(0.8)
        guess = random.choice(GuessSet.guess_set)
        print("\nMy guess:\n" + str(guess) + "\n")
        return guess

    def inventCode(self, GuessSet):
        sleep(0.8)
        code = random.choice(GuessSet.guess_set)
        return code

    def updateGuessSet(self, Model, guessSet, model_guess, right_pegs, wrong_pegs):

        for guess in guessSet:

            # Deep copies to alter for comparison.
            model_guess_copy = list(copy.deepcopy(model_guess))
            guess_copy = list(copy.deepcopy(guess))

            equal_right_place = 0
            equal_wrong_place = 0

            # Iterate through guesses in guess set. Check if the guess has an equal number of right_place pins.
            index = 0
            while index < len(guess):
                if guess_copy[index] == model_guess_copy[index]:
                    equal_right_place += 1

                    model_guess_copy[index] = 0
                    guess_copy[index] = 0

                index += 1

            # If no: eliminate guess
            if equal_right_place != right_pegs:
                Model.removeGuess(guess)
                continue

                # If yes: check if it has an equal number of wrong_place pins.
            index = 0
            while index < len(guess):
                if guess_copy[index] in model_guess_copy and not guess_copy[index] == 0:
                    equal_wrong_place += 1

                    model_guess_copy[model_guess_copy.index(guess[index])] = 0
                    guess_copy[index] = 0

                index += 1

            # If no: eliminate guess
            if equal_wrong_place != wrong_pegs:
                Model.removeGuess(guess)
                continue