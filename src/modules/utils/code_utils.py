import random
import string
from typing import Optional


class Code:
    def generate_verif_code(self, size: Optional[int] = 6, content: Optional[str] = 'mix') -> str:
        """
        Generate code
        :param size:
        :param content:
        :return:
        """
        chars: str = string.ascii_uppercase + string.digits

        def generate() -> str:
            return ''.join(random.choice(chars) for _ in range(size))

        if content == 'letters':
            chars = string.ascii_uppercase
        elif content == 'digits':
            chars = string.digits

        return generate()
