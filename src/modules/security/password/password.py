import re
import bcrypt

from modules.security.password.exceptions import PasswordException, BaseException


class Password:
    def __init__(self):
        self.MIN_LENGTH: int = 8
        self.MAX_LENGTH: int = 72

    def __check_pattern(self, password_plain: str, pattern: str, exc: BaseException) -> None:
        """
        Helper to check if the password matches the given pattern
        :param password_plain: Plain password
        :param pattern: Regex pattern to check
        :param exc: Exception to raise if the pattern does not match
        :return: None
        :raises PasswordException: If the password does not match the pattern
        """
        if re.search(pattern, password_plain) is None:
            raise exc

    def __check_min_length(self, password_plain: str) -> None:
        """
        Check if the password length is greater than or equal to the minimum length
        :param password_plain: Plain password
        :return: None
        :raises PasswordException: If the password length is less than the minimum length
        """
        if password_plain and len(password_plain) < self.MIN_LENGTH:
            raise PasswordException.password_min_len(self.MIN_LENGTH)

    def __check_max_length(self, password_plain: str) -> None:
        """
        Check if the password length is greater than or equal to the minimum length
        :param password_plain: Plain password
        :return: None
        :raises PasswordException: If the password length is greater than the maximum length
        """
        if password_plain and len(password_plain.encode('utf-8')) > self.MAX_LENGTH:
            raise PasswordException.password_max_len()

    def __check_digits(self, password_plain: str) -> None:
        """
        Check if the password contains digits
        :param password_plain: Plain password
        :return: None
        :raises PasswordException: If the password does not contain digits
        """
        self.__check_pattern(password_plain, r'[0-9]', PasswordException.password_digits())

    def __check_lower_case(self, password_plain: str) -> None:
        """
        Check if the password contains lower case letters
        :param password_plain: Plain password
        :return: None
        :raises PasswordException: If the password does not contain lower case letters
        """
        self.__check_pattern(password_plain, r'[a-z]', PasswordException.password_lower())

    def __check_upper_case(self, password_plain: str) -> None:
        """
        Check if the password contains upper case letters
        :param password_plain: Plain password
        :return: None
        :raises PasswordException: If the password does not contain upper case letters
        """
        self.__check_pattern(password_plain, r'[A-Z]', PasswordException.password_upper())

    def __check_empty(self, password_plain: str) -> None:
        """
        Check if the password is empty
        :param password_plain: Plain password
        :return: None
        :raises PasswordException: If the password is empty
        """
        if not password_plain:
            raise PasswordException.password_empty()

    def __check_type(self, password_plain: str) -> None:
        """
        Check if the password is a string
        :param password_plain: Plain password
        :return: None
        :raises PasswordException: If the password is not a string
        """
        if not isinstance(password_plain, str):
            raise PasswordException.password_type()

    def hash(self, password_plain: str) -> str:
        """
        Hash password
        :param password_plain: Plain password
        :return: Hashed password
        """
        self.__check_type(password_plain)
        self.__check_empty(password_plain)
        return bcrypt.hashpw(password_plain.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def hash_verify(self, password_plain: str, password_hashed: str) -> bool:
        """
        Verify password with hashed
        :param password_plain: Plain password
        :param password_hashed: Hashed password
        :return: True if the password matches the hashed password, False otherwise"""
        self.__check_type(password_plain)
        self.__check_empty(password_plain)
        return bcrypt.checkpw(str.encode(password_plain), str.encode(password_hashed))

    def is_strength(self, password_plain: str) -> None:
        """
        Password strength checks
        :param password_plain: Plain password
        :return: None
        :raises PasswordException: If the password does not meet the strength requirements
        """
        self.__check_type(password_plain)
        self.__check_empty(password_plain)
        self.__check_min_length(password_plain)
        self.__check_max_length(password_plain)
        self.__check_digits(password_plain)
        self.__check_lower_case(password_plain)
        self.__check_upper_case(password_plain)
