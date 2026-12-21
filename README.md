# WPM Typing Test

A simple terminal typing test built with Python's `curses` module. It chooses a random prompt from `text.txt`, displays your typing speed in words per minute, and highlights incorrect characters.

## Run

From this directory, run:

```bash
python wpm.py
```

Python 3 is required. The program uses the standard-library `curses` module.

## Controls

- Press any key to start.
- Type the displayed prompt.
- Press Backspace to correct a character.
- Press Esc to exit the test or quit after completing a prompt.

To change the prompts, edit `text.txt` and put each prompt on its own line.
