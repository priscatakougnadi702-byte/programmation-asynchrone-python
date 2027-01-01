"""Démonstration : dire bonjour à 3 personnes.

Installation : pip install django uvicorn
Lancement    : uvicorn demo:application
Page         : http://127.0.0.1:8000
"""
import asyncio
import time

from django.conf import settings
from django.core.asgi import get_asgi_application
from django.http import HttpResponse
from django.urls import path

settings.configure(
    DEBUG=True,  # pour le développement uniquement
    SECRET_KEY="cle-de-demonstration",
    ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=["127.0.0.1", "localhost"],
)

PRENOMS = ["Awa", "Koffi", "Marie"]


# Les 3 attentes se font en même temps
async def dire_bonjour(prenom):
    await asyncio.sleep(2)
    return f"Bonjour {prenom}"


async def accueil(request):
    debut = time.time()
    messages = await asyncio.gather(*(dire_bonjour(p) for p in PRENOMS))
    duree = time.time() - debut
    return HttpResponse(f"<h1>{'<br>'.join(messages)}</h1><h2>{duree:.0f} secondes</h2>")


urlpatterns = [path("", accueil)]
application = get_asgi_application()
