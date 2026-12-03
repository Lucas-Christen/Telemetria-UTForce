---
title: Suspensao dianteira
tags: [chassi, suspensao]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Suspensao dianteira

Duplo A com push rod e balancim, amortecedor na baia lateral. Hardpoints em
`susp_def.py`; a cinematica e resolvida por pose de corpo rigido, nao por
formula fechada.

## Hardpoints (lado direito)

| ponto | X | Y | Z |
|---|---|---|---|
| `LFP` | 234.8 | 144.4 | -157.0 |
| `LRP` | 220.0 | 164.4 | 120.0 |
| `LBJ` | 490.0 | 140.9 | 6.5 |
| `UFP` | 230.9 | 330.8 | -157.0 |
| `URP` | 220.0 | 318.5 | 120.0 |
| `UBJ` | 464.0 | 341.1 | 32.5 |
| `PRR` | 153.2 | 535.3 | 0.0 |
| `RA1` | 200.0 | 560.0 | 60.0 |
| `RA2` | 229.1 | 584.3 | 27.3 |
| `DR` | 257.6 | 516.5 | 78.9 |
| `DB` | 280.0 | 480.0 | -120.0 |
| `ITR` | 200.0 | 194.0 | -245.0 |
| `OTR` | 488.5 | 194.5 | -64.4 |
| `WC` | 565.0 | 260.0 | 6.5 |

## Por que o balancim fica onde fica

O balancim encostado no arco frontal e o caminho de carga mais curto do carro.
Tres layouts alternativos foram construidos e medidos por inteiro, e todos
sairam piores — ver [[10 - Decisoes descartadas]].

O preco e que a ponta do braco do push rod chega a X = 137, dentro dos 175 mm
do gabarito de T.1.2, ou seja dentro do cockpit para efeito de T.1.3.3. Isso se
resolve com a caixa de protecao descrita em [[06 - Protecoes]].
