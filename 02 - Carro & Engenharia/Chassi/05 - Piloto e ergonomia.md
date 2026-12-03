---
title: Piloto e ergonomia
tags: [chassi, ergonomia, piloto]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Piloto e ergonomia

| | |
|---|---|
| angulo do encosto | 40 graus (Posicao Reclinada, T.2.1.e) |
| arnes | 6 pontos (T.2.3.1) |
| quadril | Z = 450, Y = 173 |
| head restraint | frente em Z = 1000, espuma de 38 mm |
| tombo da cabeca apoiada | 1 grau(s) |
| faixa de estaturas | 1,60 a 1,86 m |
| ajuste da pedaleira | 120 mm |

## Manequim de 1,80 m

Alem do modelo de regras ha um corpo desenhado em `manequim.py`, para olhar no
CAD. Ele nao decide nada - as regras sao medidas em `piloto.py` - mas mostra o
que elas querem dizer.

| | |
|---|---|
| cotovelo | 117 graus |
| joelho | 145 graus |
| pedal recuado | 37 dos 120 mm de ajuste |

| folga | mm | contra |
|---|---|---|
| coxa x coluna de direcao | +37.6 | capa da coluna, raio 23 |
| joelho x aro do volante | +71.8 | aro, raio 125 |
| braco x side impact superior | +60.7 | tubo de 25,4 |
| capacete x plano do santo antonio | +107.3 | folga longitudinal |
| coxa x braco do arco frontal | +226.0 | tubo de 25,4 |
| canela x cremalheira | -0.4 | carcaca de 45 |

> [!warning] A canela passa raspando na cremalheira
> Folga de -0,4 mm contra a carcaca. Nao e reprovacao: o gabarito de T.1.2 ja
> mostra que, no plano Z = -245, o piso do espaco das pernas E o topo da
> cremalheira, e ela esta coberta pela carcaca e pelas sanfonas. Mas nao ha
> folga nenhuma: prever um apoio de canela sobre ela na Fase 9.

## O erro que a conta invertida pegou

O head restraint estava posicionado por cota de regulamento, nao por onde a
cabeca de fato para. Em Z = 1062 o piloto teria de tombar a cabeca **45 graus**
para encostar — ou seja, o pescoco segurava a cabeca a corrida inteira.

A espuma foi para Z = 1000 e o encosto de 35 para 40 graus. A cabeca passou a
descansar com **1 grau** de tombo, o cotovelo abriu de 105 para 115 graus e a
folga de F.5.6.4.a subiu de 30,4 para 53,8 mm.
