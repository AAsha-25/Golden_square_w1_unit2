from lib.make_snippet import *


'''
A function called make_snippet 
that takes a string as an argument 
and returns the first five words and 
then a '...' if there are more than that.

'''
def test_if_no_input_returns_empty():
    result = make_snippet("")
    assert result == ""

def test_if_input_four_words_returns_string():
    result = make_snippet("this string is short")
    assert result == "this string is short"

def test_if_input_words_words_returns_string():
    result = make_snippet("this string is five words")
    assert result == "this string is five words"

def test_if_input_more_than_five_words():
    result = make_snippet("this a string longer than five words")
    assert result == "this a string longer than..."

