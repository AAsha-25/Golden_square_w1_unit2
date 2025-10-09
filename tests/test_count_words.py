import pytest
from lib.count_words import *

'''
Design

A function called count_words that 
takes a string as an argument and 
returns the number of words in that string.

'''
def test_with_empty_string():
    result = count_words("")
    assert result == 0

def test_takes_string_as_arguement_resturns_intiger():
    result = count_words("text")
    assert result ==  4

def test_character_length_in_text():
    countwords = count_words("words")
    assert countwords == 5

def test_with_more_than_one_word():
    result = count_words("two words")
    assert result == 9
    
    
