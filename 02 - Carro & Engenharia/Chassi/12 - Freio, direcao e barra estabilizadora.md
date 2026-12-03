---
title: Freio, direcao e barra estabilizadora
tags: [chassi, freio, suspensao]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Freio, direcao e barra estabilizadora (Fase 8)

```
============================================================================
FASE 8 - FREIO, DIRECAO E SUSPENSAO
============================================================================

BARRA ESTABILIZADORA DIANTEIRA
  barra ...................... macica de 14 mm, 279 mm entre mancais
  bracos ..................... 60 mm, em Y = 600, Z = 80
  pega no balancim ........... raio 75 mm, igual ao braco do amortecedor
  bieleta .................... 61 mm, de (244; 583; 116) a (190; 600; 140)
  rigidez que soma ........... 180 N.m/grau  (molas.py pede 180)
  folga ao braco do arco ..... 28.4 mm

FREIOS (T.3.1)
  circuitos .................. 2 independentes, um por cilindro mestre (T.3.1.3)
  reservatorios .............. 2 x 60 ml, separados (T.3.1.4)
  linhas ..................... 4.76 mm em malha de aco (T.3.1.7)
  ponto mais baixo do sistema  Y = 267 contra 60 do chassi -> OK (T.3.1.9)
  atua nas 4 rodas, um controle, trava as 4 (T.3.1.2)
  os primeiros 90 % do curso podem regenerar; o resto aciona o hidraulico (T.3.2.4)

BOTS (T.3.3) E LUZ DE FREIO (T.3.4)
  BOTS ....................... interruptor mecanico SPST, em (-150; 252; -527), no pedestal
  abre o Shutdown Circuit, nao rearmavel pelo piloto (T.3.3.3/.4)
  luz de freio ............... 180 x 20 mm = 18 cm2 -> OK (minimo 15)
  LEDs a 18 mm -> OK (T.3.4.3); tira de 180 mm -> OK (T.3.4.4)
  altura Y = 520, entre a linha de roda (260) e o ombro (548) -> OK (T.3.4.2.c)

BATENTES E CURSOS
  batente de direcao ......... na cremalheira, curso de +-32 mm (V.3.2.4.b)
  curso de roda dianteiro .... +-25 mm = 50 mm totais -> OK (V.3.1.1)
  curso de roda traseiro ..... +-25 mm = 50 mm totais -> OK (V.3.1.1)
  batentes de curso .......... no corpo do amortecedor, nos dois eixos

FIXADORES E ROTULAS
  V.3.1.5 .................... todas as rotulas em DUPLO CISALHAMENTO
  V.3.1.4 / V.3.2.8 / T.3.1.10  fixadores de suspensao, direcao e freio sao
                               Critical Fasteners (T.8.2): grau 8.8 no minimo,
                               com trava positiva
  V.4.2.1 .................... roda com porca unica leva pino ou trava; contraporca nao serve

MASSA DA FASE 8 .............. 2.80 kg
```

## Por que a barra nao e opcional

Sem ela a transferencia lateral fica em 37,3 % na dianteira contra 44 % de peso:
o carro sai **sobrestercante de fabrica**. A barra leva a rigidez de rolagem
dianteira de 187 para 368 N.m/grau e a transferencia para os 48 % de alvo.

## O que a barra fez com a estrutura

Melhorou. Ligando os dois mancais de balancim por uma barra transversal, a
margem de solda no caso de meio-fio subiu de **0,96x para 1,08x** e a rigidez
torcional de 3160 para 3195 N.m/grau.

Os dois apoios do mancal precisaram subir de bitola C (25,4 x 1,2) para A
(25,4 x 2,4): com a secao fina eles viravam o membro mais carregado do carro,
com 228 MPa e margem de 0,79x.
