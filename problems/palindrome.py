"""
PROBLEM 2
=========================================================

Write a function that returns True if `text` reads the same forwards
and backwards, and False otherwise.

    is_palindrome("racecar")  ->  True
    is_palindrome("hello")    ->  False
"""


def is_palindrome(text: str) -> bool:
    # """Return True if text reads the same forwards and backwards."""
    # pass
    clean = ""
    reverse = ""

    for char in text:
        if char.isalnum():
            clean += char
            reverse = char + reverse
    
    # for char in clean:
    #     reverse = char + reverse

    return clean == reverse
