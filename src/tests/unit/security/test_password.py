import pytest

from modules.security.password.password import Password


def test_success():
    """Test for the correct password"""
    Password().is_strength('TestPwd123+')


def test_empty():
    """Test for empty password"""
    with pytest.raises(Exception):
        Password().is_strength('')


def test_short():
    """Test for short password"""
    with pytest.raises(Exception):
        Password().is_strength('TestpPwd')


def test_without_uppercase():
    """Test for password without uppercase letters"""
    with pytest.raises(Exception):
        Password().is_strength('testpwd')


def test_without_lowercase():
    """Test for password without lowercase letters"""
    with pytest.raises(Exception):
        Password().is_strength('TESTPWD')


def test_without_digits():
    """Test for password without digits"""
    with pytest.raises(Exception):
        Password().is_strength('...')


def test_wrong_type():
    """Test for the wrong type of password"""
    with pytest.raises(Exception):
        Password().is_strength(None)

    with pytest.raises(Exception):
        Password().is_strength(123)

    with pytest.raises(Exception):
        Password().is_strength(Exception)


def test_hashability():
    """Test for password hashing"""
    pwd = 'TestPwd123+'
    hashed = Password().hash(pwd)
    assert isinstance(hashed, str) == True
    assert hashed is not None
    assert hashed != pwd


def test_hash_similarity():
    """Test for password hashing similarity"""
    pwd = 'TestPwd123+'
    hashed_1 = Password().hash(pwd)
    assert isinstance(hashed_1, str) == True
    assert hashed_1 is not None

    hashed_2 = Password().hash(pwd)
    assert isinstance(hashed_2, str) == True
    assert hashed_2 is not None
    assert hashed_1 != hashed_2


def test_hash_verify_success():
    """Test for password hash verification"""
    pwd = 'TestPwd123+'
    hashed = Password().hash(pwd)

    is_verified = Password().hash_verify(pwd, hashed)
    assert is_verified == True


def test_hash_verify_fail():
    """Test for password hash verification failure"""
    pwd = 'TestPwd123+'
    wrong_pwd = 'TestPwd123'
    hashed = Password().hash(pwd)

    is_verified = Password().hash_verify(pwd, hashed)
    assert is_verified == True

    is_verified_wrong = Password().hash_verify(wrong_pwd, hashed)
    assert is_verified_wrong == False
