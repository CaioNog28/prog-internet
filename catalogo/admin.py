from django.contrib import admin
from .models import Jogo


@admin.register(Jogo)
class JogoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "plataforma", "genero", "ano_lancamento", "concluido")
    list_filter = ("plataforma", "genero", "concluido")
    search_fields = ("titulo", "plataforma", "genero")
    ordering = ("titulo",)
