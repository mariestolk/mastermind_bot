from itertools import product

class Solutions:
    """
    This class is the datastructure that maintains all possible solutions for MODE = 1.
    """

    def __init__(self, pins, colors) -> None:
        self.pins = pins
        self.colors = colors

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

    # Generates all possible combinations
    def generate_all(pins, colors):
        all_combinations = list(product(range(colors), repeat=pins))
        return all_combinations