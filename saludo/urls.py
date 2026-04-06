from django.urls import path
from .views import UserView # Cambiamos hola_mundo por UserView

urlpatterns = [
    path('', UserView.as_view()), # Agregamos .as_view() porque ahora es una clase
]