---
title: Analise estrutural
tags: [chassi, fem, estrutural]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Analise estrutural

FEM de barra de 12 graus de liberdade com alivio inercial.

| | |
|---|---|
| rigidez torcional (ponto de carga) | **3195 N.m/grau** |
| rigidez torcional (base do arco frontal) | 4222 N.m/grau |

## Casos de servico

| caso | membro critico | tensao | margem no tubo | margem na solda |
|---|---|---|---|---|
| Bump 3 g (roda externa) | Apoio da barra estabilizadora - dianteiro R | 103 MPa | 2.97x | 1.75x |
| Frenagem 1,5 g | Amarracao inferior traseira R | 97 MPa | 3.13x | 1.85x |
| Curva 1,5 g (roda externa) | Tirante do balancim R | 96 MPa | 3.17x | 1.87x |
| Combinado 1,06 g / 1,06 g | Amarracao inferior traseira R | 150 MPa | 2.04x | 1.20x |
| Meio-fio: 2,5 g vertical + 1 g lateral | Tirante do balancim R | 166 MPa | 1.83x | 1.08x |
| Bump 3 g (roda externa) | Torre do amortecedor traseiro R | 96 MPa | 3.17x | 1.87x |
| Frenagem 1,5 g | Vertical traseira dos pivos R | 36 MPa | 8.56x | 5.05x |
| Tracao 0,3 g | Torre do amortecedor traseiro R | 35 MPa | 8.71x | 5.14x |
| Curva 1,5 g (roda externa) | Vertical dianteira dos pivos R | 87 MPa | 3.52x | 2.08x |
| Combinado 1,06 g / 1,06 g | Vertical traseira dos pivos R | 82 MPa | 3.71x | 2.19x |
| Meio-fio: 2,5 g vertical + 1 g lateral | Vertical dianteira dos pivos R | 152 MPa | 2.00x | 1.18x |

> [!note] Caso dimensionante
> **Meio-fio: 2,5 g vertical + 1 g lateral**, em "Tirante do balancim R": 166 MPa,
> margem de 1.08x na regiao soldada.

## Cargas de prova do regulamento

| caso | membro critico | tensao | margem na solda |
|---|---|---|---|
| T.2.4.3   cinto de ombro - 15 kN em um ponto | Longarina de cockpit R | 683 MPa | 0.26x |
| F.7.9.1.a cinto de ombro - 30 kN nos dois pontos | Longarina de cockpit L | 722 MPa | 0.25x |
| T.2.4.3   cinto subabdominal - 15 kN em um ponto | Side impact inferior R | 755 MPa | 0.24x |
| F.10.5.7.b pack - 15 kN vertical em "MH_PK_R" | Suporte do braco - superior R | 255 MPa | 0.71x |
| F.10.5.7.b pack - 15 kN lateral em "MH_PK_R" | Suporte do braco - inferior (2) R | 675 MPa | 0.27x |
| F.10.5.7.b pack - 15 kN longitudinal em "MH_PK_R" | Vertical dianteira dos pivos R | 318 MPa | 0.57x |
| F.10.5.7.b pack - 15 kN vertical em "PK_RT_R" | Vertical dianteira dos pivos R | 64 MPa | 2.82x |
| F.10.5.7.b pack - 15 kN lateral em "PK_RT_R" | Vertical dianteira dos pivos R | 453 MPa | 0.40x |
| F.10.5.7.b pack - 15 kN longitudinal em "PK_RT_R" | Vertical dianteira dos pivos R | 394 MPa | 0.46x |
| F.10.5.7.b pack - 15 kN vertical em "PK_RB_R" | Coluna dianteira dos pivos R | 53 MPa | 3.37x |
| F.10.5.7.b pack - 15 kN lateral em "PK_RB_R" | Coluna dianteira dos pivos R | 249 MPa | 0.72x |
| F.10.5.7.b pack - 15 kN longitudinal em "PK_RB_R" | Coluna dianteira dos pivos R | 92 MPa | 1.96x |
| F.10.5.7.b pack - 15 kN vertical em "PK2_T_R" | Longarina superior do pack (traseira) R | 246 MPa | 0.73x |
| F.10.5.7.b pack - 15 kN lateral em "PK2_T_R" | Longarina superior do pack (traseira) R | 352 MPa | 0.51x |
| F.10.5.7.b pack - 15 kN longitudinal em "PK2_T_R" | Longarina superior do pack (traseira) R | 125 MPa | 1.44x |
| F.10.5.7.b pack - 15 kN vertical em "PK2_B_R" | Longarina superior do pack (traseira) R | 231 MPa | 0.78x |
| F.10.5.7.b pack - 15 kN lateral em "PK2_B_R" | Longarina traseira inferior R | 307 MPa | 0.59x |
| F.10.5.7.b pack - 15 kN longitudinal em "PK2_B_R" | Coluna traseira dos pivos R | 136 MPa | 1.32x |
| F.10.5.7.b pack - 15 kN vertical em "MH_B_R" | Suporte do braco - superior R | 250 MPa | 0.72x |
| F.10.5.7.b pack - 15 kN lateral em "MH_B_R" | Travessa do assoalho Z=1120 (externa) R | 264 MPa | 0.68x |
| F.10.5.7.b pack - 15 kN longitudinal em "MH_B_R" | Coluna dianteira dos pivos R | 69 MPa | 2.62x |
| F.8.4 anteparo frontal - 95 kN do atenuador de espuma | Amarracao superior traseira L | 893 MPa | 0.20x |

> [!warning] Estas sao cargas de PROVA, nao de servico
> Margens abaixo de 1 aqui significam que a **orelha** — nao a treliça — precisa
> de analise de solido e provavelmente de reforco local. Ver a lista em
> [[01 - Estado de conformidade]].
