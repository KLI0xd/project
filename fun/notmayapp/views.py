from django.shortcuts import render
from django.http import HttpRequest,HttpResponse

def main(request: HttpRequest) -> HttpRequest:
    jmeno = "Klio"
    barva = "Blue"
    return render(request , 'index.html',{
        'jmeno':jmeno,
        'barva':barva
    })

def backup(request: HttpRequest) -> HttpRequest:
    return HttpResponse("hai welcome to the app °.°!")

def article_main(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Tohle je hlavni article.")

def article(request: HttpRequest,article_id: int,name: str = '') -> HttpResponse:
    return HttpResponse(
        "Tohle je clanek c.{}. {}".format(article_id, "Nazev tohoto clanku je: {}".format(
            name) if name else "Tenhle clanek nema nazev."
        ))

def article(request: HttpRequest,article_id: int,name: str) -> HttpResponse:
    return HttpResponse(f"Tohle je clanek c.{article_id} a ma nazev {name}")


def article_uniq(request):
    return HttpResponse("Tohle je unikatni clanek")   