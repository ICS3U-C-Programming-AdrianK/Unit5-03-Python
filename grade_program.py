#!/usr/bin/env python3
# Created by : Adrian student
# Date : 6th dec 2026
# This program gets an ontario grading level from user
# and returns the middle percentage mark of that level.


def calc_mark(level):
    if level == "4+":
        mark = 97.5
    elif level == "4":
        mark = 90.5
    elif level == "4-":
        mark = 83
    elif level == "3+":
        mark = 78
    elif level == "3":
        mark = 74.5
    elif level == "3-":
        mark = 71
    elif level == "2+":
        mark = 68
    elif level == "2":
        mark = 64.5
    elif level == "2-":
        mark = 61
    elif level == "1+":
        mark = 58
    elif level == "1":
        mark = 54.5
    elif level == "1-":
        mark = 51
    else:
        mark = -1

    return mark


def main():
    # Get level to convert from user
    level = input("Enter the level you want to convert to percentage : ")

    # Call function calc_mark(level)
    result = calc_mark(level)

    # Display middle mark to user
    print(f"The middle percentage for a level {level} is : {result}%")


if __name__ == "__main__":
    main()
