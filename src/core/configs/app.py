from core.settings import settings


def app_config() -> dict:
    return {
        'title': settings.PROJECT_NAME,
        'summary': settings.PROJECT_SUMMARY,
        'description': settings.PROJECT_DESCRIPTION,
        'version': str(settings.ENVIRONMENT + ' ' + settings.APP_VERSION),
        'debug': settings.IS_DEBUG,
        'contact': {
            'name': settings.CONTACT_NAME,
            'url': settings.CONTACT_URL,
            'email': settings.CONTACT_EMAIL,
        },
        'openapi_url': '/api/schema/',
        'docs_url': f'{settings.SWAGGER_URL}',
        'redoc_url': f'{settings.REDOC_URL}',
        'swagger_ui_parameters': {
            'persistAuthorization': True,
            'filter': True,
            'tryItOutEnabled': True,
            'withCredentials': True,
            'deepLinking': True,
            'showExtensions': True,
            'showCommonExtensions': True,
        },
        'servers': [
            {
                'url': settings.BACKEND_DOMAIN,
                'description': f'env: {settings.ENVIRONMENT} | version: {settings.APP_VERSION}',
            }
        ],
    }
