from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina_inicial, name="inicio"),
    path("api/jogos/", views.jogos, name="api_jogos"),
    path("api/jogos/<int:jogo_id>/", views.jogo_detalhe, name="api_jogo_detalhe"),
]
