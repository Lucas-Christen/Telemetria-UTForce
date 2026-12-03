---
title: Geometria e cotas
tags: [chassi, geometria]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Geometria e cotas

Fonte unica: `chassis_def.py`. Sistema de coordenadas: **X** lateral (+ direita),
**Y** vertical (+ cima, 0 = solo), **Z** longitudinal (+ para tras, 0 = eixo
dianteiro).

## Parametros principais

| parametro | valor |
|---|---|
| `WHEELBASE` | 1590.0 |
| `TRACK_F` | 1130.0 |
| `TRACK_R` | 1180.0 |
| `TIRE_R` | 260.0 |
| `Z_FBH` | -650.0 |
| `Z_FH` | 150.0 |
| `Z_MH` | 1120.0 |
| `Z_RS` | 1420.0 |
| `Z_REAR` | 2030.0 |
| `Y_FLOOR` | 60.0 |
| `Y_MH_TOP` | 1150.0 |
| `Y_FH_TOP` | 660.0 |
| `BEND_R` | 90.0 |
| `SEAT_ANGLE` | 40.0 |
| `Y_AXLE` | 260.0 |

## Bitolas de tubo

| classe | secao | parede |
|---|---|---|
| `A` | redondo 25.4 mm | 2.4 mm |
| `B` | quadrado 25.4 mm | 1.2 mm |
| `C` | redondo 25.4 mm | 1.2 mm |
| `D` | redondo 31.75 mm | 2.4 mm |
| `E` | redondo 38.1 mm | 2.4 mm |

## Contagem

- nos definidos: **74**
- membros: **109**
- arcos: **2**
- massa so de tubo: **76.1 kg**
