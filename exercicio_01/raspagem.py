"""Exercício 1 — Catálogo de cursos.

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

    cursos = soup.find_all("article", class_="curso")
    print(f"Total de cursos encontrados: {len(cursos)}\n")

    for i, curso in enumerate(cursos, start=1):
        nome = curso.find("h2", class_="nome").get_text(strip=True)
        area = curso.find("span", class_="area").get_text(strip=True)
        carga = curso.find("span", class_="carga-horaria").get_text(strip=True)

        print(f"Curso {i}: {nome}")
        print(f"  Área.........: {area}")
        print(f"  Carga horária: {carga}")
        print("  Assuntos estudados:")
        for j, item in enumerate(curso.find("ul", class_="assuntos").find_all("li"), start=1):
            print(f"    {j}. {item.get_text(strip=True)}")
        print("-" * 40)


if __name__ == "__main__":
    main()
