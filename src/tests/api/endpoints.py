class BaseEndpoints:
    def __init__(self):
        self.BASE_API_URL: str = '/api/v1'


class AuthEndpoints(BaseEndpoints):
    def auth_access(self, method: str, role: str) -> str:
        return f'{self.BASE_API_URL}/auth/access/{method}/{role}/'

    def auth_refresh(self, role: str) -> str:
        return f'{self.BASE_API_URL}/auth/refresh/{role}/'


class UserEndpoints(BaseEndpoints):
    def user(self) -> str:
        return f'{self.BASE_API_URL}/user/'

    def user_password_set(self) -> str:
        return f'{self.BASE_API_URL}/user/password/set/'

    def user_password_change(self) -> str:
        return f'{self.BASE_API_URL}/user/password/change/'

    def user_password_forgot_request(self, method: str) -> str:
        return f'{self.BASE_API_URL}/user/password/forgot/request/{method}/'

    def user_password_forgot_validate(self) -> str:
        return f'{self.BASE_API_URL}/user/password/forgot/validate/code/'

    def user_password_forgot_submit(self, method: str) -> str:
        return f'{self.BASE_API_URL}/user/password/forgot/submit/{method}/'


class RootEndpoints(BaseEndpoints):
    def root(self) -> str:
        return '/'

    def root_api(self) -> str:
        return '/api/'

    def root_api_v1(self) -> str:
        return '/api/v1/'


class DocsEndpoints(BaseEndpoints):
    def docs_swagger(self) -> str:
        return '/api/swagger/'

    def docs_redoc(self) -> str:
        return '/api/redoc/'

    def docs_schema(self) -> str:
        return '/api/schema/'


class TechnicalEndpoints(BaseEndpoints):
    def healthcheck(self) -> str:
        return '/healthcheck/'


class MonitoringEndpoints(BaseEndpoints):
    def metrics(self) -> str:
        return '/metrics'


class Endpoints(
    AuthEndpoints,
    UserEndpoints,
    #
    RootEndpoints,
    DocsEndpoints,
    TechnicalEndpoints,
    MonitoringEndpoints,
): ...
