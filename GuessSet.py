import itertools as it

class GuessSet:
    """Constructs and maintains the @code{list} of legal guesses.
    """
    def __init__(self, num_of_pegs, num_of_colors):
        self.num_of_pegs = num_of_pegs
        self.num_of_colors = num_of_colors
        self.colors = []

        i = 0
        while i < self.num_of_colors:
            self.colors.append(i+1)
            i += 1

        self.guess_set = []
        self.constructGuessSet()

    def constructGuessSet(self):
        """Function that constructs set of legal guesses using the number of colors given
            and number of pegs provided to the class.
        """  

        color_comb_set = it.combinations_with_replacement(self.colors,self.num_of_pegs)
        for color in color_comb_set:
            color_permutation = it.permutations(color,self.num_of_pegs)
            for guess in color_permutation:
                if guess in self.guess_set:
                    continue
                self.addGuess(guess)

    def removeGuess(self, guess):
        self.guess_set.remove(guess)
    
    def addGuess(self, guess):
        self.guess_set.append(guess)

    def printGuessSet(self):
        print("\nCurrent Guess-set: ")
        for guess in self.guess_set:
            print(guess)
        print()