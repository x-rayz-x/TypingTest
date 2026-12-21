import curses
from curses import wrapper
import time
import random

def start_screen(stdscr):
     stdscr.clear()
     stdscr.addstr("Welcome to the Speed Typing Test!")
     stdscr.addstr("\nPress any key to begin!")
     stdscr.refresh()
     stdscr.getkey()

def display_test(stdscr, target, current, wpm=0):
    stdscr.addstr(target)
    stdscr.addstr(1, 0, f"WPM : {wpm}")
            
    for i ,char in enumerate(current):
        correct_char = target[i]
        color = curses.color_pair(1)
        if char != correct_char:
            color = curses.color_pair(2)
        stdscr.addstr(0, i, char, color)

def load_text():
    with open("text.txt", "r") as f:
        lines = f.readlines()
        return random.choice(lines).strip()
    
def wpm_test(stdscr):
    target_text = load_text()
    current_text = []
    wpm = 0
    start_time = time.time()
    stdscr.timeout(50)

    try:
        while True:
            time_elapsed = max(time.time() - start_time, 1)
            wpm = round((len(current_text) / (time_elapsed / 60)) / 5)

            stdscr.clear()
            display_test(stdscr, target_text, current_text, wpm)
            stdscr.refresh()

            if ''.join(current_text) == target_text:
                return True

            try:
                key = stdscr.getkey()
            except curses.error:
                continue

            if key == "\x1b":
                return False

            if key in ("KEY_BACKSPACE", "\b", "\x7f"):
                if current_text:
                    current_text.pop()
            elif len(key) == 1 and key.isprintable() and len(current_text) < len(target_text):
                current_text.append(key)
    finally:
        stdscr.timeout(-1)

        

# standard screen
def main(stdscr):
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)
    
    start_screen(stdscr)
    while True:
        if not wpm_test(stdscr):
            break

        stdscr.addstr(2, 0, "You completed the text! Press any key to continue...")
        key = stdscr.getkey()
        
        if key == "\x1b":
            break

wrapper(main)
