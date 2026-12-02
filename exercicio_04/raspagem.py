"""Exercício 4 — Biblioteca.

Inicie o servidor dentro desta pasta antes de executar:
    python -m http.server --bind 127.0.0.1 8000
"""
import sys

import requests
from bs4 import BeautifulSoup

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/index.html"


def extrair_livros(soup):
    livros = []
    for div in soup.find_all("div", class_="livro"):
        palavras = [li.get_text(strip=True) for li in div.find("ul", class_="palavras-chave").find_all("li")]
        livros.append({
            "titulo": div.find("h2", class_="titulo").get_text(strip=True),
            "autor": div.find("span", class_="autor").get_text(strip=True),
            "ano": div.find("span", class_="ano").get_text(strip=True),
            "genero": div.find("span", class_="genero").get_text(strip=True),
            "situacao": div.find("span", class_="situacao").get_text(strip=True),
            "palavras_chave": palavras,
        })
    return livros


def imprimir_livro(livro):
    print(f"Título.........: {livro['titulo']}")
    print(f"Autor..........: {livro['autor']}")
    print(f"Ano............: {livro['ano']}")
    print(f"Gênero.........: {livro['genero']}")
    print(f"Situação.......: {livro['situacao']}")
    print("Palavras-chave.:")
    for palavra in livro["palavras_chave"]:
        print(f"   • {palavra}")
    print("-" * 40)


def main():
    resposta = requests.get(URL, timeout=10)
    resposta.raise_for_status()
    resposta.encoding = "utf-8"
    soup = BeautifulSoup(resposta.text, "html.parser")

    livros = extrair_livros(soup)

    print(f"=== ACERVO COMPLETO ({len(livros)} livros) ===\n")
    for livro in livros:
        imprimir_livro(livro)

    disponiveis = [l for l in livros if l["situacao"] == "Disponível"]
    print(f"\n=== LIVROS DISPONÍVEIS ({len(disponiveis)}) ===\n")
    for livro in disponiveis:
        imprimir_livro(livro)


if __name__ == "__main__":
    main()
