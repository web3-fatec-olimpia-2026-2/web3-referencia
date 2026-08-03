"""O PAINEL DE RAMAIS da recepção.

Cada path() e um ramal: quando alguem "disca" a URL,
o painel decide qual recepcionista (view) atende.
"""
from django.contrib import admin
from django.urls import path

from saudacao.views import ola

urlpatterns = [
    path('admin/', admin.site.urls),
    path('ola/', ola),
]
