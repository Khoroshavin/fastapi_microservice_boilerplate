from datetime import datetime

from faker import Faker


fake: Faker = Faker()


class UserEntity:
    def __init__(self):
        self.password: str = fake.password()
        self.name: str = fake.first_name()
        self.surname: str = fake.last_name()
        self.email: str = self.__generate_email()
        self.phone: str = fake.phone_number()[:16]
        self.access_token: str = ''
        self.refresh_token: str = ''

    def __generate_email(self) -> str:
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S%f')[:-3]
        return f'{timestamp}@example.com'

    def data(self) -> dict:
        return {
            'password': self.password,
            'name': self.name,
            'surname': self.surname,
            'email': self.email,
            'phone': self.phone,
        }

    def data_without_password(self) -> dict:
        data = self.data()
        data.pop('password', None)
        return data
