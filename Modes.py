from GuessSet import GuessSet
from Controller import Controller
from time import sleep
import copy

def playMasterMind(turns=10, colors=8, pegs=4, mode=1):
    # Create a new game
    controller = Controller()
    Model = GuessSet(pegs, colors)

    # Game Loop
    turn = 0

    print("\nPlease think of a code and I will try to guess it.\n")

    while turn < turns:

        print("GuessSet size :", len(Model.guess_set))
        print("Turn:", turn+1)

        model_guess = controller.guessTurn(Model)

        guessSet = Model.guess_set
        # Deep copy to iterate over.
        copy_guessSet = copy.deepcopy(guessSet)

        right_pegs, wrong_pegs = controller.askRightWrongPegs(pegs)
        if right_pegs == -1:
            break

        controller.updateGuessSet(Model, copy_guessSet, model_guess, right_pegs, wrong_pegs)

        if len(Model.guess_set) == 0:
            sleep(0.8)
            print("\n\nYou Cheated.\n\n")
            sleep(0.8)
            break

        turn += 1

    if turn == turns:
        print ("\n\n\nYOU WIN, GG\n\n\n")

def playerGuesses(turns=4, colors=8, pegs=4, mode=1):
    # Create a new game
    controller = Controller()
    Model = GuessSet(pegs, colors)

    # Computer picks random code
    # code = controller.inventCode(Model)
    code = (6, 8, 6, 2)
    print(f"My code is: {code}")

    turn = 0

    while turn < turns:

        userGuess = input("Please make a guess: \n")

        # Check that the input are numbers.
        while userGuess.isnumeric() == False or len(userGuess) != pegs:
            sleep(0.8)
            if userGuess.isnumeric() == False:
                print("\nPlease enter an integer code without spaces.")
            if len(userGuess) != pegs:
                print(f"\nPlease enter {pegs} pegs.")
            sleep(0.8)
            userGuess = input("\nWhat is your guess? ")

        userGuess = userGuess

        # Loop for correct place correct color.
        # NOTE: This HAS to take place before the wrong place correct color loop.
        i = 0
        correct_counter = 0
        while i < pegs:
            if int(userGuess[i]) == code[i]:
                correct_counter += 1
                userGuess = userGuess[:i] + '0' + userGuess[i+1:]
            i+=1

        print(f"You have {correct_counter} pins in the right place.")

        # Loop for wrong place correct color.
        i = 0
        wrong_counter = 0
        for digit in code:
            if any(digit in int(userGuess)):
                wrong_counter += 1
        

        turn += 1

        print(f"You have {wrong_counter} pins of the right color in the wrong place.")