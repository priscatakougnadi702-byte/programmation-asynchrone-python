import asyncio
import time
from django.conf import settings

settings.configure(
DEBUG=True,
SECRET_KEY="demo",
ROOT_URLCONF=__name__,
ALLOWED_HOSTS=["127.0.0.1"],
)

from django.core.asgi import get_asgi_application
from django.http import HttpResponse
from django.urls import path


def accueil(request):
	return HttpResponse('<a href="/sync/">Synchrone</a> <a href="/async/">Asynchrone</a>')

def vue_sync(request):
	debut = time.perf_counter()
	time.sleep(1)
	time.sleep(1)
	return HttpResponse(f"Synchrone : {time.perf_counter() - debut:.1f} s")

async def vue_async(request):
	debut = time.perf_counter()
	await asyncio.gather(asyncio.sleep(1), asyncio.sleep(1))
	return HttpResponse(f"Asynchrone : {time.perf_counter() - debut:.1f} s")

urlpatterns = [
	path("",accueil),
    path("sync/",vue_sync),
    path("async/",vue_async),
]
application = get_asgi_application()