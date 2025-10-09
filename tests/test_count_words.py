import pytest
from lib.count_words import *

'''
Design

A function called count_words that 
takes a string as an argument and 
returns the number of words in that string.

'''

def test_takes_string_as_arguement_resturns_intiger():
    result = count_words("text")
    assert result ==  4

def test_character_length_in_text():
    countwords = count_words("words")
    assert countwords == 5
    
