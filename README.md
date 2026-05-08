# Mastermind Bot

A Python implementation of the classic Mastermind code-breaking game where the computer attempts to guess a secret color code you create.

## How It Works

1. You think of a secret code (combination of colored pegs)
2. The computer makes a guess
3. You provide feedback on the guess (correct position vs. correct color, wrong position)
4. The computer narrows down possibilities and guesses again
5. The computer wins by guessing your code within the turn limit

## Features

- Configurable game parameters (turns, colors, pegs)
- Intelligent guess narrowing based on feedback
- Cheating detection (validates your feedback)

## Getting Started

```bash
python main.py
```

## Known Limitations

- **Command-line only**: No GUI interface yet
- **Single mode**: Only computer guesses mode is implemented; reversed mode (you guess the computer's code) is not yet functional
- **Incomplete guesser**: The `codeGuesser.py` module needs implementation for the guessing algorithm

## Future Enhancements

- GUI interface
- Reversed game mode
- Improved AI guessing strategy