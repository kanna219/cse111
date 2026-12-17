import pytest
from login_system import check_birthdate_format, password_hash, password_checker

def test_check_birthdate_format():
    """Verify that birthdate validation correctly checks for exactly 8 digits."""
   
    assert check_birthdate_format("2005112") == False   
    assert check_birthdate_format("2005abcd") == False

def test_password_hash():
    """Verify that the password hashing function generates unique SHA-256 hashes."""
    
    assert password_hash("ValidPassword123") == "33cc630f9147349edc0667a9cfdb944a9bab72570c2f311a511152cd8b27ea1b"
    assert password_hash("A1b2C3d4E5f6") == "679abcbc1cf752443ea0dcfdeb481de68e12dd09abec44e93fdf720c609a33f7"

    assert password_hash("my_secret") == password_hash("my_secret")

def test_password_checker():
    """Verify that the password complexity rules (length, upper, lower, number) are strictly followed."""
    
    assert password_checker("ValidPassword123") == True
    assert password_checker("A1b2C3d4E5f6") == True
    assert password_checker("Abc123") == False
    assert password_checker("lowercase123456") == False
    assert password_checker("UPPERCASE123456") == False
    assert password_checker("NoNumbersLetters") == False


pytest.main(["-v", "--tb=line", "-rN", __file__])
