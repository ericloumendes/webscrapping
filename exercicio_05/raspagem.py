"""Exercício 5 — Cardápio por categorias.

Inicie o servidor dentro desta pasta antes de executar:
    python -m http.server --bind 127.0.0.1 8000
"""
import sys

import requests
from bs4 import BeautifulSoup

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/index.html"


def main():
    resposta = requests.get(URL, timeout=10)
    resposta.raise_for_status()
    resposta.encoding = "utf-8"
    soup = BeautifulSoup(resposta.text, "html.parser")

    # 1) Localiza cada seção do cardápio
    secoes = soup.find_all("section", class_="secao")

    for secao in secoes:
        categoria = secao.find("h2", class_="categoria").get_text(strip=True)
        print("=" * 50)
        print(f"  {categoria.upper()}")
        print("=" * 50)

        # 2) Percorre apenas os itens pertencentes a esta seção
        for item in secao.find_all("div", class_="item"):
            nome = item.find("h3", class_="nome").get_text(strip=True)
            descricao = item.find("p", class_="descricao").get_text(strip=True)
            preco = item.find("span", class_="preco").get_text(strip=True)
            print(f"  {nome:<30} {preco:>10}")
            print(f"    {descricao}")
        print()


if __name__ == "__main__":
    main()
