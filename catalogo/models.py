from django.db import models


class Jogo(models.Model):
    titulo = models.CharField("título", max_length=120)
    plataforma = models.CharField("plataforma", max_length=80)
    genero = models.CharField("gênero", max_length=60)
    ano_lancamento = models.PositiveSmallIntegerField("ano de lançamento")
    concluido = models.BooleanField("concluído", default=False)

    class Meta:
        ordering = ["titulo"]
        verbose_name = "jogo"
        verbose_name_plural = "jogos"

    def __str__(self):
        return f"{self.titulo} ({self.plataforma})"
