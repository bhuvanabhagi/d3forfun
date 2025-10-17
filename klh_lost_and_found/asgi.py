from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'klh_lost_and_found.settings')

application = get_asgi_application()