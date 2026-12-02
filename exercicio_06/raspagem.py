"""Exercício 6 — Agenda de eventos.

Inicie o servidor dentro desta pasta antes de executar:
    python -m http.server --bind 127.0.0.1 8000
"""
import sys
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/index.html"


def extrair_eventos(soup):
    eventos = []
    for artigo in soup.find_all("article", class_="evento"):
        link = artigo.find("a", class_="inscricao")
        eventos.append({
            "nome": artigo.find("h2", class_="nome").get_text(strip=True),
            "data": artigo.find("span", class_="data").get_text(strip=True),
            "horario": artigo.find("span", class_="horario").get_text(strip=True),
            "local": artigo.find("span", class_="local").get_text(strip=True),
            "palestrantes": [p.get_text(strip=True) for p in artigo.find_all("span", class_="palestrante")],
            "link_texto": link.get_text(strip=True),
            "link_href": link.get("href"),
        })
    return eventos


def main():
    resposta = requests.get(URL, timeout=10)
    resposta.raise_for_status()
    resposta.encoding = "utf-8"
    soup = BeautifulSoup(resposta.text, "html.parser")

    eventos = extrair_eventos(soup)

    for i, e in enumerate(eventos, start=1):
        multiplos = len(e["palestrantes"]) > 1
        print("=" * 60)
        print(f"Evento {i}: {e['nome']}")
        print(f"  Data.......: {e['data']}")
        print(f"  Horário....: {e['horario']}")
        print(f"  Local......: {e['local']}")
        print(f"  Palestrante{'s' if multiplos else ''}: {', '.join(e['palestrantes'])}")
        if multiplos:
            print(f"  >> Este evento possui {len(e['palestrantes'])} palestrantes.")
        print(f"  Inscrição..: texto='{e['link_texto']}'  href='{e['link_href']}'")
        print(f"               URL completa: {urljoin(URL, e['link_href'])}")
    print("=" * 60)

    com_varios = [e for e in eventos if len(e["palestrantes"]) > 1]
    print(f"\nEventos com mais de um palestrante ({len(com_varios)}):")
    for e in com_varios:
        print(f"  - {e['nome']} ({len(e['palestrantes'])} palestrantes)")


if __name__ == "__main__":
    main()
