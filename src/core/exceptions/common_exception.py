from fastapi import status

from core.exceptions.base_exception import BaseException
from core.exceptions.common_exception_messages import CommonExceptionMessages


class CommonException:
    @staticmethod
    def bad_request() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, CommonExceptionMessages.bad_request())

    @staticmethod
    def technical_issue() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, CommonExceptionMessages.technical_issue())

    @staticmethod
    def failed() -> BaseException:
        return BaseException(status.HTTP_400_BAD_REQUEST, CommonExceptionMessages.failed())

    @staticmethod
    def unauthorized() -> BaseException:
        return BaseException(status.HTTP_401_UNAUTHORIZED, CommonExceptionMessages.unauthorized())

    @staticmethod
    def forbidden() -> BaseException:
        return BaseException(status.HTTP_403_FORBIDDEN, CommonExceptionMessages.forbidden())

    @staticmethod
    def not_found() -> BaseException:
        return BaseException(status.HTTP_404_NOT_FOUND, CommonExceptionMessages.not_found())

    @staticmethod
    def method_not_allowed() -> BaseException:
        return BaseException(status.HTTP_405_METHOD_NOT_ALLOWED, CommonExceptionMessages.method_not_allowed())

    @staticmethod
    def conflict() -> BaseException:
        return BaseException(status.HTTP_409_CONFLICT, CommonExceptionMessages.conflict())

    @staticmethod
    def unsupported() -> BaseException:
        return BaseException(status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, CommonExceptionMessages.unsupported())

    @staticmethod
    def failed_dependency() -> BaseException:
        return BaseException(status.HTTP_424_FAILED_DEPENDENCY, CommonExceptionMessages.failed_dependency())

    @staticmethod
    def upgrade_required() -> BaseException:
        return BaseException(status.HTTP_426_UPGRADE_REQUIRED, CommonExceptionMessages.upgrade_required())

    @staticmethod
    def many_requests() -> BaseException:
        return BaseException(status.HTTP_429_TOO_MANY_REQUESTS, CommonExceptionMessages.many_requests())
