from fastapi_babel import _


class CommonExceptionMessages:
    @staticmethod
    def bad_request() -> str:
        return _('Bad request')

    @staticmethod
    def technical_issue() -> str:
        return _('Technical issue')

    @staticmethod
    def failed() -> str:
        return _('Finished unsuccessfully')

    @staticmethod
    def unauthorized() -> str:
        return _('Unauthorized')

    @staticmethod
    def forbidden() -> str:
        return _('Forbidden')

    @staticmethod
    def not_found() -> str:
        return _('Not found')

    @staticmethod
    def method_not_allowed() -> str:
        return _('Method not allowed')

    @staticmethod
    def conflict() -> str:
        return _('Conflict')

    @staticmethod
    def unsupported() -> str:
        return _('Unsupported')

    @staticmethod
    def failed_dependency() -> str:
        return _('Failed dependency')

    @staticmethod
    def upgrade_required() -> str:
        return _('Upgrade required')

    @staticmethod
    def many_requests() -> str:
        return _('Too many requests')
