---
title: Massa, CG e tilt
tags: [chassi, massa]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Massa, CG e tilt

| item | massa (kg) | Y (mm) | Z (mm) |
|---|---|---|---|
| chassi (tubos) | 76.1 | 420 | 760 |
| piloto | 68.0 | 330 | 600 |
| pack 20S20P | 34.0 | 130 | 1738 |
| motor WEG | 40.0 | 195 | 1260 |
| inversor CVW300 | 8.0 | 300 | 1200 |
| diferencial (no chassi) | 12.0 | 260 | 1590 |
| correntes e coroas | 6.0 | 255 | 1450 |
| rodas e pneus dian. | 13.0 | 260 | 0 |
| rodas e pneus tras. | 13.0 | 260 | 1590 |
| suspensao dianteira | 9.0 | 300 | 0 |
| suspensao traseira | 11.0 | 300 | 1590 |
| semi-eixos e juntas | 5.0 | 260 | 1590 |
| freios | 9.0 | 260 | 795 |
| direcao (coluna, volante, cremalheira) | 6.5 | 320 | -160 |
| pedaleira e cilindros mestre | 6.0 | 230 | -460 |
| atenuador e placa anti-intrusao | 3.0 | 290 | -760 |
| assento, cintos e head restraint | 8.0 | 420 | 700 |
| protecoes (T.1.3.3, T.1.7, T.1.8, T.5.2) | 10.5 | 219 | 621 |
| barra estabilizadora, freio e batentes | 2.8 | 480 | 100 |
| carroceria e diversos | 20.0 | 350 | 700 |
| **total** | **360.9** | **300** | **884** |

## Tilt test (IN.11.2)

- inclinacao atingida: **63.0 graus** (exige 60)
- altura de CG maxima admissivel: **341 mm**
- margem: **40 mm**

> [!tip] Vigiar sempre
> Rode `massas.py` depois de cada mudanca e pare se o CG passar de 320 mm.
