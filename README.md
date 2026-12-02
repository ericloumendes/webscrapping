# Lista de Exercícios — HTML, DOM e Beautiful Soup

Enunciado: [docs/Exercicios_Webscraping.pdf](docs/Exercicios_Webscraping.pdf)

| Pasta | Exercício |
|---|---|
| `exercicio_01` | Catálogo de cursos |
| `exercicio_02` | Loja de informática |
| `exercicio_03` | Portal de notícias |
| `exercicio_04` | Biblioteca |
| `exercicio_05` | Cardápio por categorias |
| `exercicio_06` | Agenda de eventos |

Cada pasta contém um `index.html` (Parte A) e um `raspagem.py` (Parte B).

## Como executar

```bash
pip install -r requirements.txt

# Terminal 1 — servidor dentro da pasta do exercício
cd exercicio_01
python -m http.server --bind 127.0.0.1 8000

# Terminal 2 — script de raspagem
cd exercicio_01
python raspagem.py
```

Os scripts acessam `http://127.0.0.1:8000/index.html` por padrão. Para usar outra URL, passe-a como argumento
(no exercício 3, o primeiro argumento é a categoria a filtrar: `python raspagem.py Esportes`).
