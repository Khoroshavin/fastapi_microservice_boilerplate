import os

from django.core.wsgi import get_wsgi_application

from whitenoise import WhiteNoise

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app_admin.settings')

# application = get_wsgi_application()

application = WhiteNoise(get_wsgi_application(), root='static')
# application.add_files("../static/assets")
