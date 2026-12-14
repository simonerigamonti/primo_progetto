from django.urls import path
from .views import giornalistaDetailView, home, articoloDetailView, listaArticoli, queryBase, index_news

app_name = 'news'

urlpatterns = [
    path('', index_news, name="index_news"),
    path('home', home, name="homeview"),
    path("articoli/<int:pk>", articoloDetailView, name="articolo_detail"),
    path("giornalisti/<int:pk>", giornalistaDetailView, name="giornalista_detail"),
    path("lista_articoli/", listaArticoli, name="lista_articoli"),
    path("lista_articoli/<int:pk>", listaArticoli, name="lista_articoli_giornalista"),
    path("query_base", queryBase, name="query_base"),
]
