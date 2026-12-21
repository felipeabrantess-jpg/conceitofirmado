# Fonte da montagem do devocional "Enraizados — Epístola de Tiago"

Reconstrói `Devocional_Tiago.pdf` a partir do .docx. Os scripts usam o caminho de trabalho `W` definido no topo de cada arquivo (ajuste para a sua pasta).

1. `pandoc Devocional_de_Tiago_Revisado.docx -t html -o t.html --wrap=none`
2. Baixar as fontes (Lora, Poppins, Playfair Display, Great Vibes) para `fonts/`.
3. Colocar a capa A4 em `img/capa.jpg` (`../capa_enraizados_a4.jpg`).
4. `python3 raster.py && node raster.js $W/` (gera faixas e figuras em `img/gen/`).
5. `python3 adapt.py` (ajusta páginas curtas, grava `tight.json`) e depois `python3 finalize.py` (gera o PDF).

Requisitos: Python (bs4, pyphen, pypdf, pillow, pypdfium2), Node com Playwright/Chromium, pandoc, poppler.
