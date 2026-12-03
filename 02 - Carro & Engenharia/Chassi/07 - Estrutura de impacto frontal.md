---
title: Estrutura de impacto frontal
tags: [chassi, impacto, regulamento]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Estrutura de impacto frontal (F.8)

```
==========================================================================
F.8 - ESTRUTURA DE IMPACTO FRONTAL
==========================================================================
atenuador  250 x 200 x 200 mm, de Z = -664.2 a -864.2
placa AIP  390.4 x 354.4 x 1.5 mm de aco, em Z = -664.2 a -662.7

REQUISITO FUNCIONAL (F.8.8.2) - cenario de 300 kg a 7,0 m/s
  energia a absorver ......... 7350 J
  curso de esmagamento ....... 140 mm (70% de 200)
  forca media ................ 52.5 kN
  desaceleracao media ........ 17.8 g   (maximo 20)
  tensao de esmagamento ...... 1.05 MPa na area de 250 x 200

POSICAO (F.8.5.6)
  ponto mais baixo do chassi . Y = 47.3 mm -> plano da regra em Y = 222.3
  aresta inferior do atenuador Y = 190.0 mm  -> OK (F.8.5.6.a)
  area de 200 x 200 cruzando o plano: OK (F.8.5.6.b)

PERFIS
  anteparo externo ........... 385.4 x 349.4 mm
  placa AIP .................. 390.4 x 354.4 mm  -> OK (F.8.2.2.b)
  F.8.4.3 dispara em 400 x 350: nao por cota, mas sim se o atenuador for o padrao de favo
  X-brace do anteparo ........ duas diagonais bitola B, no chassi
```
