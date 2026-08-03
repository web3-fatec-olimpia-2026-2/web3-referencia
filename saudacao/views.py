from django.http import HttpResponse


def ola(request):
    """O RECEPCIONISTA: atende o ramal /ola/ e devolve a resposta.

    Aula 01 - ISW-030 - FATEC Olimpia
    Troque o texto abaixo pelo seu nome e recarregue a pagina.
    """
    return HttpResponse("<h1>Olá! Aqui é a FATEC Olímpia.</h1>")
