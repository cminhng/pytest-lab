from problems.palindrome import is_palindrome

def test_cactus_is_not_palindrome():
    #assert is_palindrome("cactus") is False
    #arrange
    text = "cactus"
    #act
    result = is_palindrome(text)
    #assert
    assert result is False

def test_racecar_is_palindrome():
    #assert is_palindrome("racecar") is True
    #arrange
    text = "racecar"
    #act
    result = is_palindrome(text)
    #assert
    assert result is True

def test_tacocat_is_palindrome():
    #assert is_palindrome("tacocat") is True
    #arrange
    text = "tacocat"
    #act
    result = is_palindrome(text)
    #assert
    assert result is True

def test_empty_string():
    #assert is_palindrome("") is True
    #arrange
    text = ""
    #act
    result = is_palindrome(text)
    #assert
    assert result is True

def test_single_character():
    #assert is_palindrome("a") is True
    #arrange
    text = "a"
    #act
    result = is_palindrome(text)
    #assert
    assert result is True

def test_case_sensitivity():
    #assert is_palindrome("Racecar") is False
    #arrange
    text = "Racecar"
    #act
    result = is_palindrome(text)
    #assert
    assert result is False

def test_space():
    #assert is_palindrome("never odd or even") is True
    #arrange
    text = "never odd or even"
    #act
    result = is_palindrome(text)
    #assert
    assert result is True
    
