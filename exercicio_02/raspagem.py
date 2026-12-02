"""Exercício 2 — Loja de informática.

Inicie o servidor dentro desta pasta antes de executar:
    python -m http.server --bind 127.0.0.1 8000
"""
import sys

import requests
from bs4 import BeautifulSoup

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/index.html"
CAMPOS = ["nome", "fabricante", "categoria", "preco", "estoque"]


def extrair_produtos(soup):
    produtos = []
    for linha in soup.select("#produtos tr.produto"):
        produtos.append({campo: linha.find("td", class_=campo).get_text(strip=True) for campo in CAMPOS})
    return produtos


def imprimir_tabela(produtos):
    cabecalho = f"{'Nome':<24} {'Fabricante':<11} {'Categoria':<14} {'Preço':>12}  {'Estoque':<14}"
    print(cabecalho)
    print("-" * len(cabecalho))
    for p in produtos:
        print(f"{p['nome']:<24} {p['fabricante']:<11} {p['categoria']:<14} {p['preco']:>12}  {p['estoque']:<14}")


def main():
    resposta = requests.get(URL, timeout=10)
    resposta.raise_for_status()
    resposta.encoding = "utf-8"
    soup = BeautifulSoup(resposta.text, "html.parser")

    produtos = extrair_produtos(soup)

    print(f"=== TODOS OS PRODUTOS ({len(produtos)}) ===\n")
    imprimir_tabela(produtos)

    disponiveis = [p for p in produtos if p["estoque"] == "Disponível"]
    print(f"\n=== PRODUTOS DISPONÍVEIS ({len(disponiveis)}) ===\n")
    imprimir_tabela(disponiveis)


if __name__ == "__main__":
    main()
