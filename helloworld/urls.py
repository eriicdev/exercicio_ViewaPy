from django.contrib import admin
from django.urls import path
from .views import hello_world  # importa a função que criamos




urlpatterns = [
    path('admin/', admin.site.urls),
    path('', hello_world),  # rota principal que exibe Hello World
]


