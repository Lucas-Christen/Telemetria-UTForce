---
title: Decisoes descartadas
tags: [chassi, decisoes]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Decisoes descartadas

O que foi construido, medido e jogado fora. Existe para nao ser tentado de novo.

## Suspensao dianteira sobre o teto do footbox (estilo F2)

Num F2 o teto e um deck de carbono largo e plano. Aqui sao dois tubos de 25 mm
subindo inclinados com 300 mm de vao. Exigiu tripe, dois tirantes, push rod de
585 mm, e o braco do arco virou caminho de carga.

- margem de solda no meio-fio: 0,96x -> **0,91x**
- conjunto **190 mm mais alto**, cinco membros a mais por lado

Duas amarras geometricas que sairam dessa tentativa e valem guardar:

1. O push rod **nao pode** apontar para a linha de centro: indo da rotula inferior
   (X = 490) a um balancim em X = 130 ele cruza o braco do arco em X = 158.
2. Com o amortecedor deitado em Z o eixo do balancim fica **obrigatoriamente**
   horizontal, porque tem de ser perpendicular aos dois ao mesmo tempo. Dai o
   braco do amortecedor so ir para dentro se subir junto: 35 mm para dentro
   custam 49 mm de altura.

## Balancim com o braco do push rod virado para a frente

Tentativa de tirar a ponta de dentro de |X| = 175 sem subir nada. Nessa
inclinacao o push rod chega a X = 258 ja em Y = 478, que e por onde o
amortecedor corre: **colisao de 38,9 mm** em curso pleno.

## Balancim por fora do amortecedor

Geometricamente o melhor dos tres: um unico par apertado em toda a varredura.
Mas tira o balancim de junto do arco frontal e o apoio vira balanco sobre o
footbox.

| apoio do mancal | tensao no meio-fio | margem de solda |
|---|---|---|
| pe vertical no suporte do anteparo | 386 MPa | 0,47x |
| duas pernas ate a longarina inferior | 354 MPa | 0,51x |

E a rigidez torcional caiu de 3161 para **2973 N.m/grau**.

## Amortecedor direto na bandeja, sem balancim

Medido e descartado no papel: com o topo na lateral do footbox (X = 245) a
relacao de movimento cai para 0,19, ou o amortecedor deita 59 graus e cai para
0,29. Para chegar a 0,55 o topo teria de ficar em X = 419 — 175 mm para fora da
lateral, numa torre em balanco dentro da caixa de roda. O chassi e estreito
demais em relacao a bitola. E por isso que o carro tem balancim.

## Recuar o banco 67 mm (Fase 1, opcao A)

Passava em F.5.6.6 mas punha o capacete 11,4 mm DENTRO do santo antonio. O que
amarrava era o head restraint, nao o arco. Trocado por avancar o anteparo 80 mm.
