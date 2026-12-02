"""Exercício 3 — Portal de notícias.

Inicie o servidor dentro desta pasta antes de executar:
    python -m http.server --bind 127.0.0.1 8000

Uso:
    python raspagem.py [categoria] [url]
    (categoria padrão: Tecnologia)
"""
import sys

import requests
from bs4 import BeautifulSoup

CATEGORIA_ESCOLHIDA = sys.argv[1] if len(sys.argv) > 1 else "Tecnologia"
URL = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8000/index.html"


def extrair_noticias(soup):
    noticias = []
    for artigo in soup.find_all("article", class_="noticia"):
        noticias.append({
            "categoria": artigo.find("span", class_="categoria").get_text(strip=True),
            "titulo": artigo.find("h2", class_="titulo").get_text(strip=True),
            "data": artigo.find("time", class_="data").get_text(strip=True),
            "resumo": artigo.find("p", class_="resumo").get_text(strip=True),
            "autor": artigo.find("p", class_="autor").find("strong").get_text(strip=True),
        })
    return noticias


def main():
    resposta = requests.get(URL, timeout=10)
    resposta.raise_for_status()
    resposta.encoding = "utf-8"
    soup = BeautifulSoup(resposta.text, "html.parser")

    noticias = extrair_noticias(soup)

    for i, n in enumerate(noticias, start=1):
        print("=" * 60)
        print(f"Notícia {i}")
        print(f"  Categoria: {n['categoria']}")
        print(f"  Título...: {n['titulo']}")
        print(f"  Data.....: {n['data']}")
        print(f"  Autor....: {n['autor']}")
        print(f"  Resumo...: {n['resumo']}")
    print("=" * 60)

    filtradas = [n for n in noticias if n["categoria"].lower() == CATEGORIA_ESCOLHIDA.lower()]
    print(f"\nTítulos da categoria '{CATEGORIA_ESCOLHIDA}' ({len(filtradas)}):")
    for n in filtradas:
        print(f"  - {n['titulo']}")


if __name__ == "__main__":
    main()
