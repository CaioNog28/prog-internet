import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Jogo


CAMPOS_OBRIGATORIOS = ("titulo", "plataforma", "genero", "ano_lancamento")


def jogo_para_dict(jogo):
    return {
        "id": jogo.id,
        "titulo": jogo.titulo,
        "plataforma": jogo.plataforma,
        "genero": jogo.genero,
        "ano_lancamento": jogo.ano_lancamento,
        "concluido": jogo.concluido,
    }


def ler_json(request):
    try:
        dados = json.loads(request.body or "{}")
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, JsonResponse({"erro": "JSON inválido."}, status=400)
    if not isinstance(dados, dict):
        return None, JsonResponse({"erro": "O corpo da requisição deve ser um objeto JSON."}, status=400)
    return dados, None


def validar_dados(dados, parcial=False):
    campos = CAMPOS_OBRIGATORIOS if not parcial else tuple(c for c in CAMPOS_OBRIGATORIOS if c in dados)
    for campo in campos:
        valor = dados.get(campo)
        if valor is None or (isinstance(valor, str) and not valor.strip()):
            return f"O campo {campo} é obrigatório."

    if "ano_lancamento" in dados:
        ano = dados["ano_lancamento"]
        if isinstance(ano, bool) or not isinstance(ano, int) or ano < 1950 or ano > 2100:
            return "O campo ano_lancamento deve ser um número inteiro entre 1950 e 2100."

    if "concluido" in dados and not isinstance(dados["concluido"], bool):
        return "O campo concluido deve ser verdadeiro ou falso."
    return None


def pagina_inicial(request):
    return render(request, "catalogo/index.html")


@csrf_exempt
def jogos(request):
    if request.method == "GET":
        lista = [jogo_para_dict(jogo) for jogo in Jogo.objects.all()]
        return JsonResponse({"jogos": lista})

    if request.method == "POST":
        dados, erro_json = ler_json(request)
        if erro_json:
            return erro_json
        erro_validacao = validar_dados(dados)
        if erro_validacao:
            return JsonResponse({"erro": erro_validacao}, status=400)

        jogo = Jogo.objects.create(
            titulo=dados["titulo"].strip(),
            plataforma=dados["plataforma"].strip(),
            genero=dados["genero"].strip(),
            ano_lancamento=dados["ano_lancamento"],
            concluido=dados.get("concluido", False),
        )
        return JsonResponse(jogo_para_dict(jogo), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def jogo_detalhe(request, jogo_id):
    try:
        jogo = Jogo.objects.get(pk=jogo_id)
    except Jogo.DoesNotExist:
        return JsonResponse({"erro": "Jogo não encontrado."}, status=404)

    if request.method == "GET":
        return JsonResponse(jogo_para_dict(jogo))

    if request.method == "PUT":
        dados, erro_json = ler_json(request)
        if erro_json:
            return erro_json
        erro_validacao = validar_dados(dados, parcial=True)
        if erro_validacao:
            return JsonResponse({"erro": erro_validacao}, status=400)

        for campo in ("titulo", "plataforma", "genero"):
            if campo in dados:
                setattr(jogo, campo, dados[campo].strip())
        if "ano_lancamento" in dados:
            jogo.ano_lancamento = dados["ano_lancamento"]
        if "concluido" in dados:
            jogo.concluido = dados["concluido"]
        jogo.save()
        return JsonResponse(jogo_para_dict(jogo))

    if request.method == "DELETE":
        jogo.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)
