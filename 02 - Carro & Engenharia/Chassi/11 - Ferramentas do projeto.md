---
title: Ferramentas do projeto
tags: [chassi, ferramentas]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Ferramentas do projeto

Toda a geometria e parametrica e nasce de `chassis_def.py`. Mudar um numero la
propaga para o CAD, para a FEM e para as checagens.

| arquivo | o que faz |
|---|---|
| `chassis_def.py` | fonte unica da geometria do chassi: nos, membros, bitolas |
| `susp_def.py` | hardpoints da suspensao dianteira e cinematica |
| `rear_def.py` | traseira: diferencial, semi-eixos, bercos |
| `transmissao.py` | relacoes, desempenho e o custo do eixo travado |
| `dir_ped.py` | coluna, volante, cremalheira, pedaleira e cilindros mestre |
| `piloto.py` | modelo do piloto, cintos e head restraint |
| `manequim.py` | manequim de 1,80 m desenhado, para conferencia visual |
| `atenuador.py` | placa anti-intrusao e atenuador de impacto (F.8) |
| `protecoes.py` | scatter shields, finger guards, assoalho e corta-fogo |
| `molas.py` | molas, frequencias, balanco de rolagem e barra estabilizadora |
| `fase8.py` | barra estabilizadora, freios, BOTS, luz de freio e batentes |
| `massas.py` | tabela de massas, CG e tilt test |
| `check_rules.py` | TODAS as checagens de regulamento automatizadas |
| `gabarito.py` | gabarito de secao interna de T.1.2, como ensaio que ANDA |
| `verificacao.py` | folga com a suspensao em curso — chassi, moveis e paineis |
| `interf_solidos.py` | interferencia volumetrica entre solidos do CAD |
| `build_car.py` | exporta o STEP do carro completo, com nome em cada corpo |
| `build_car_lib.py` | a montagem em si — o STEP e a verificacao veem os mesmos corpos |
| `build_freecad.py` | macro do FreeCAD: gera a treliça com rotulo em cada tubo |
| `render_car.py` | vistas em PNG |
| `fem/torsao.py` | rigidez torcional |
| `fem/cargas.py` | casos de carga de servico e de prova |
| `docs_obsidian.py` | gera esta documentacao |

## Sistema de eixos

O projeto trabalha em **Y para cima**: X lateral (+ direita), Y vertical
(0 = solo), Z longitudinal (+ para tras, 0 = eixo dianteiro). Todas as cotas
desta documentacao estao nesse sistema.

O FreeCAD e o SolidWorks trabalham em **Z para cima**, entao `build_car.py`
gira o modelo na exportacao:

```
(x, y, z)_modelo  ->  (x, -z, y)_CAD
```

| vista do CAD | o que mostra |
|---|---|
| Top / Bottom | topo / fundo do carro, bico para cima |
| Right / Left | lado direito / esquerdo, bico para a esquerda |
| **Rear** | o **bico** do carro |
| **Front** | a **traseira** do carro |

> [!note] A troca Front/Rear nao tem conserto
> Num sistema destro, direita x cima = para TRAS, sempre. A vista Front mostra
> a face em -Y, e -Y = X x Z = direita x cima. Logo, com X na direita do carro e
> Z para cima, a face que Front mostra e necessariamente a traseira. So daria
> para inverter pondo o X do CAD na ESQUERDA do carro - e ai Right e Left e que
> trocariam. Entre as duas trocas ficou a que mantem Right = lado direito.

Para exportar sem girar: `python build_car.py --eixos modelo`.

## Ordem de verificacao depois de qualquer mudanca

```
python check_rules.py        # regulamento
python gabarito.py           # T.1.2
python build_car.py          # CAD
python interf_solidos.py     # interferencia estatica
python verificacao.py        # folga em curso
cd fem && python torsao.py && python cargas.py
python massas.py             # CG e tilt
python docs_obsidian.py      # esta documentacao
```
