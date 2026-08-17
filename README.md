# First Non Repeating Character

This is my solution for the first non-repeating character problem.

## How it works
The program takes a string and finds the first character that only shows up once. If everyting repeats, it returns `-1`. It handles case sensitivity, spaces and special characters correctly.
I used a dictionary to count the frequencies of each character in a first pass. Then, I loop through the string again and return the first char that has a count of 1. 
Time complexit O(n) because it just loops over the string twice.
Space complexity: O(1) space since the maximum number of unique characters is limited

## run the code
Make sure you have python installed. You can run the code by opening your terminal in this folder and typing:

```bash
python first_non_repeating_char.py
```
The script includes some test cases at the bottom that will run and print the results automatiaclly. 
