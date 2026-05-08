import random
import copy

class Keeper:
    
    def __init__(self, pins, colors) -> None:
        self.pins = pins
        self.colors = colors

        code = self.create_code(self.pins, self.colors)

    # converts number to color (MAX 10 colors)
    color_dict = {
        0 : 'red',
        1 : 'blue',
        2 : 'green',
        3 : 'yellow',
        4 : 'orange',
        5 : 'pink',
        6 : 'white',
        7 : 'brown',
        8 : 'purple',
        9 : 'grey'
    }

    # Creates arbitrary code in form of list of numbers
    def create_code(self, pins, colors):
        code = []

        for i in range(pins):
            code.append(random.randint(0,(colors-1)))

        return code
    
    # Function checks answer given by user
    def check_answer(self, answer):
        right_position = 0
        wrong_position = 0

        # deep copy of code that can be modified
        code_copy = copy.deepcopy(self.code)

        for i in range(answer):

            # Count colors in right position
            if answer[i] == self.code_copy[i]:
                right_position += 1
                code_copy[i] = '.'

            # TODO: Count colors in wrong position
            elif answer[i] in self.code_copy:
                wrong_position += 1
                pass

        
