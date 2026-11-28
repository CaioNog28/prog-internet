from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Jogo",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("titulo", models.CharField(max_length=120, verbose_name="título")),
                ("plataforma", models.CharField(max_length=80, verbose_name="plataforma")),
                ("genero", models.CharField(max_length=60, verbose_name="gênero")),
                ("ano_lancamento", models.PositiveSmallIntegerField(verbose_name="ano de lançamento")),
                ("concluido", models.BooleanField(default=False, verbose_name="concluído")),
            ],
            options={
                "verbose_name": "jogo",
                "verbose_name_plural": "jogos",
                "ordering": ["titulo"],
            },
        ),
    ]
