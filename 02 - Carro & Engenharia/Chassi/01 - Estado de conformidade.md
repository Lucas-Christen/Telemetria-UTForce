---
title: Estado de conformidade
tags: [chassi, regulamento, estado]
atualizado: 20/09/2026
gerado_por: docs_obsidian.py
---

> [!warning] Nota gerada automaticamente
> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do
> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,
> mude a geometria ou a checagem que o alimenta.

# Estado de conformidade

Gerado de `check_rules.py`, `gabarito.py` e `estado_fem.json`.

**140 aprovacoes · 0 reprovacoes**

> [!success] Nenhuma reprovacao
> Todas as checagens automaticas passam.

## Falta verificar

O que segue **nao tem checagem automatica** porque ainda nao foi modelado ou
porque exige analise que o modelo de barras nao faz. E a lista real de
pendencias do projeto.

### Mecanica

| fase | item | regra | estado |
|---|---|---|---|
| Fase 8 | Rotulas em duplo cisalhamento | V.3.1.5 | decidido e declarado; detalhar cada orelha no desenho de fabricacao |
| Fase 8 | Fixacao de roda com trava | V.4.2.1 | decidido: pino ou trava, contraporca nao serve; peca nao desenhada |
| Fase 8 | Roteamento das linhas de freio | T.3.1.7 | reservatorios e pontos definidos; traçado das linhas nao modelado |
| Fase 9 | Jacking point traseiro | VE.2.1 | conflita com os caixotes do pack; resolver junto da Fase 4 |
| Fase 9 | Push bar | VE.2.2 | nao modelado |
| Fase 9 | Numeros, nome da escola, area de 250 x 200 mm no nariz | VE.3 | nao modelado |
| Fase 4 | Pack em 3 modulos ou mais | EV.5.1.1 | adiado por decisao; recuperar o volume perdido na Fase 7 |

### Estrutural

| fase | item | regra | estado |
|---|---|---|---|
| FEA | Orelhas de cinto - 15 kN e 30 kN | T.2.4.3, F.7.9.1.a | a treliça passa; a ORELHA em si pede FEA de solido |
| FEA | Fixacao do head restraint - 900 N tras / 300 N lateral | T.2.8.4 | FEA de solido |
| FEA | Orelhas de suspensao | - | FEA de solido |
| FEA | Pontos de fixacao do pack - 15 kN cada | F.10.5.7.b | FEA de solido |

### Fabricacao

| fase | item | regra | estado |
|---|---|---|---|
| - | 37 cruzamentos de meio de vao no chassi | F.3 | fabricaveis; exigem corte e solda topo a topo, declarar no SES |

### Submissao

| fase | item | regra | estado |
|---|---|---|---|
| PS | SES com a geometria final | F.2 | nao iniciado |
| PS | Relatorio do atenuador (IAD) | F.8.8.1 | o atenuador e custom: vale um ano de competicao |

### Eletrica

| fase | item | regra | estado |
|---|---|---|---|
| - | Todo o sistema de tracao, AMS, IMD, TSAL, shutdown | EV.1 a EV.11 | fora do escopo mecanico; nao auditado aqui |

## Aprovado — lista completa

| regra | o que foi verificado | medido |
|---|---|---|
| `F.3.2.1.a / F.3.4.1` | anteparo frontal: exige Size B, usa classe B | I=11366/8509  A=116.2/114  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.b / F.3.4.1` | suporte do anteparo: exige Size C, usa classe B | I=11366/6695  A=116.2/91  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.c / F.3.4.1` | arco frontal: exige Size A, usa classe A | I=11592/11320  A=173.4/173  OD=25.4/25.0  e=2.4/2.0 |
| `F.3.2.1.d / F.3.4.1` | bracing do arco frontal: exige Size B, usa classe B | I=11366/8509  A=116.2/114  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.e / F.3.4.1` | side impact: exige Size B, usa classe E | I=43076/8509  A=269.2/114  OD=38.1/25.0  e=2.4/1.2 |
| `F.3.2.1.e / F.3.4.1` | side impact: exige Size B, usa classe B | I=11366/8509  A=116.2/114  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.g / F.3.4.1` | santo antonio: exige Size A, usa classe A | I=11592/11320  A=173.4/173  OD=25.4/25.0  e=2.4/2.0 |
| `F.3.2.1.h / F.3.4.1` | bracing do santo antonio: exige Size B, usa classe D | I=23988/8509  A=221.3/114  OD=31.75/25.0  e=2.4/1.2 |
| `F.3.2.1.h / F.3.4.1` | bracing do santo antonio: exige Size B, usa classe E | I=43076/8509  A=269.2/114  OD=38.1/25.0  e=2.4/1.2 |
| `F.3.2.1.h / F.3.4.1` | bracing do santo antonio: exige Size B, usa classe B | I=11366/8509  A=116.2/114  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.i / F.3.4.1` | suporte do bracing: exige Size C, usa classe D | I=23988/6695  A=221.3/91  OD=31.75/25.0  e=2.4/1.2 |
| `F.3.2.1.j / F.3.4.1` | fixacao de cinto: exige Size B, usa classe A | I=11592/8509  A=173.4/114  OD=25.4/25.0  e=2.4/1.2 |
| `F.3.2.1.j / F.3.4.1` | fixacao de cinto: exige Size B, usa classe B | I=11366/8509  A=116.2/114  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.k / F.3.4.1` | barra de cinto de ombro: exige Size A, usa classe A | I=11592/11320  A=173.4/173  OD=25.4/25.0  e=2.4/2.0 |
| `F.3.2.1.m / F.3.4.1` | fixacao/protecao do pack: exige Size B, usa classe E | I=43076/8509  A=269.2/114  OD=38.1/25.0  e=2.4/1.2 |
| `F.3.2.1.m / F.3.4.1` | fixacao/protecao do pack: exige Size B, usa classe B | I=11366/8509  A=116.2/114  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.n / F.3.4.1` | protecao de componente: exige Size C, usa classe C | I=6695/6695  A=91.2/91  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.n / F.3.4.1` | protecao de componente: exige Size C, usa classe A | I=11592/6695  A=173.4/91  OD=25.4/25.0  e=2.4/1.2 |
| `F.3.2.1.n / F.3.4.1` | protecao de componente: exige Size C, usa classe B | I=11366/6695  A=116.2/91  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.n / F.3.4.1` | protecao de componente: exige Size C, usa classe E | I=43076/6695  A=269.2/91  OD=38.1/25.0  e=2.4/1.2 |
| `F.3.2.1.n / F.3.4.1` | protecao de componente: exige Size C, usa classe D | I=23988/6695  A=221.3/91  OD=31.75/25.0  e=2.4/1.2 |
| `F.3.2.1.o / F.3.4.1` | tubo estrutural: exige Size C, usa classe C | I=6695/6695  A=91.2/91  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.o / F.3.4.1` | tubo estrutural: exige Size C, usa classe A | I=11592/6695  A=173.4/91  OD=25.4/25.0  e=2.4/1.2 |
| `F.3.2.1.o / F.3.4.1` | tubo estrutural: exige Size C, usa classe B | I=11366/6695  A=116.2/91  OD=25.4/25.0  e=1.2/1.2 |
| `F.3.2.1.o / F.3.4.1` | tubo estrutural: exige Size C, usa classe E | I=43076/6695  A=269.2/91  OD=38.1/25.0  e=2.4/1.2 |
| `F.3.2.1.o / F.3.4.1` | tubo estrutural: exige Size C, usa classe D | I=23988/6695  A=221.3/91  OD=31.75/25.0  e=2.4/1.2 |
| `F.5.2.1` | Santo antonio principal: raio de dobra >= 3xOD | 90 mm / min 76.2 mm |
| `F.5.8.1 / F.5.7.2` | Santo antonio principal: gerado como peca unica continua | 1 corpo |
| `F.5.2.1` | Arco frontal: raio de dobra >= 3xOD | 90 mm / min 76.2 mm |
| `F.5.8.1 / F.5.7.2` | Arco frontal: gerado como peca unica continua | 1 corpo |
| `F.5.8.4` | Largura interna do santo antonio na base >= 380 mm | 554.6 mm |
| `F.5.8.3` | Inclinacao do santo antonio em vista lateral < 10 graus | 0.00 graus |
| `F.5.9.4` | Braco fixado a <= 160 mm do topo do santo antonio | 140.0 mm |
| `F.5.9.5` | Angulo incluso santo antonio / braco >= 30 graus | 55.3 graus |
| `F.5.9.6` | Bracos do santo antonio retos, sem dobras | reto por construcao |
| `F.5.9.3` | Bracos no lado correto da vertical do topo | inclinacao do arco +0.0 mm, bracos para tras |
| `F.6.3.4` | Braco do arco frontal a <= 50 mm do topo | 0.0 mm |
| `F.6.3.3.a` | Braco do arco frontal chega ao anteparo frontal | FB_T |
| `F.6.3.6` | Bracos do arco frontal retos | reto por construcao |
| `F.5.7.6` | Arco frontal < 20 graus da vertical acima do side impact | 0.00 graus |
| `F.6.4.4.b` | Borda de topo do side impact superior na zona 290-345 mm | 315.4 mm acima de Y=47.3 |
| `F.6.4.3` | Minimo 3 membros de side impact por lado | 5 membros |
| `F.3.2.1.e vs .f` | Side impact superior e reto (peca unica, nao Size D) | desvio do no intermediario 0.00 mm |
| `F.6.2.3` | Minimo 3 membros de suporte do anteparo por lado | 3 membros |
| `F.6.2.3.a` | Superior a <= 50 mm do topo do anteparo | 12.7 mm |
| `F.6.2.3.a` | Superior a <= 50 mm abaixo do topo do side impact superior | 0.0 mm |
| `F.6.5.1` | Barra de fixacao do cinto de ombro presente | peca unica, Size A |
| `T.2.6.1` | Angulo do cinto de ombro entre 10 acima e 20 abaixo da horizontal | -1.9 graus abaixo |
| `F.5.6.4.a` | Capacete a >= 50 mm da linha santo antonio - arco frontal | 53.8 mm |
| `F.5.6.4.b` | Capacete a >= 50 mm da linha santo antonio - base do bracing | 302.6 mm |
| `T.2.5.4 / T.2.5.5` | Angulo do cinto subabdominal entre 60 e 80 graus | 66.1 graus |
| `T.1.5.1.a` | Ponto mais baixo do banco nao abaixo da face superior do tubo mais baixo | banco Y=73.0 / tubo Y=72.7 |
| `T.1.5.1.b` | Longarina longitudinal sob o banco (redundancia estrutural) | ST150 -> ST1120, classe B |
| `T.1.3.1` | Quadril do piloto contido na estrutura principal | quadril +-100 mm dentro de +-279 mm |
| `F.8.5.6.a` | Base do atenuador de impacto a <= 175 mm do fundo do side impact inferior | 140.0 mm (limite 175, folga 35.0 mm) |
| `F.8.4.3` | Perfil externo do anteparo <= 400 x 350 mm (senao exige X-brace) | 385 x 349 mm |
| `F.8.4.2.b` | Altura util do anteparo comporta atenuador de 100 mm | 349 mm |
| `F.5.2.3` | Toda quebra de membro tem tubo de apoio no plano (<= 30 graus) | 46 quebras detectadas, 0 sem apoio |
| `F.11.1.3` | Pack abaixo da altura do mount do cinto de ombro | topo do pack 175 mm / barra de ombro 560 mm |
| `F.10.5.7 / F.10.5.2.c` | Pontos de fixacao do pack disponiveis para massa de 34 kg | exige 8, geometria comporta 8 (max 2 por vao entre nos) |
| `F.6.3.6` | Bracos do arco frontal apontam para a frente, nao para o piloto | componente longitudinal -800 mm |
| `F.5.7.8` | Perimetro do arco frontal sem secao concava no topo | topo em Y=672.7 mm, perfil convexo |
| `F.5.9.3.c` | Santo antonio vertical: bracos permitidos para qualquer lado | inclinacao +0.0 mm -> vertical |
| `Conectividade` | Todo extremo de membro cai sobre outro membro ou no compartilhado | nenhum membro solto |
| `F.6.3.4` | Braco do arco frontal a <= 50 mm do topo (ponto REAL do tubo) | 12.7 mm abaixo do topo Y=672.7 |
| `Conectividade / F.6.3.4` | Fixacao do braco sobre trecho reto real do arco (nao no vertice virtual) | X=150.0, tangencia da dobra em X=162.95 |
| `F.5.6.3.b` | Dobra do arco frontal a menos de 25 mm do ponto de fixacao do braco | 12.95 mm |
| `Boa pratica` | Simetria perfeita (lado esquerdo gerado por espelhamento) | desvio 0.00e+00 mm |
| `T.3.1.9` | Nenhuma parte do sistema de freio abaixo do assoalho em vista lateral | peca mais baixa Y=197.3, assoalho Y=149.2 |
| `T.3.2.2` | Alavanca do pedal aguenta 2000 N com margem 1,5x ao escoamento | 176 MPa, margem 1.73x |
| `T.4.2.2` | Dois sensores APPS eletricamente separados no pivo do acelerador | bloco APPS duplo em X=+52 |
| `F.5.6.6` | Quadril a >= 915 mm da face traseira do prato do pedal | 920 mm (quadril Z=450, prato Z=-470) |
| `T.1.3.2` | Pernas do piloto a frente do arco frontal ficam abaixo da tubulacao estrutural | joelho em [ 49. 438.  89.]; excesso maximo -212 mm em Z=89 |
| `T.1.2.2.b` | Gabarito de 350x350 passa de Z=220 a Z=-370 | janela de 350 mm em todo o trajeto |
| `F.6.6.2` | Pe do braco do santo antonio apoiado por dois membros: um no side impact superior, outro no inferior | superior: Suporte do braco - superior | inferior: Suporte do braco - inferior (1) + Suporte do braco - inferior (2) |
| `F.5.16 / F.11.2.4` | Baia do motor (Z=1120 a 1420) totalmente triangulada em vista lateral | triangulada |
| `F.11.2.1 / F.11.2.3` | Pack com membro inferior, membro na altura de 175 mm e diagonal, em toda a extensao | coberto de ponta a ponta |
| `F.8.4.2` | Atenuador com 200 mm de comprimento, 200 de largura e 100 de altura no minimo | 250 x 200 x 200 mm |
| `F.8.5.6.a` | Aresta inferior dianteira do atenuador a <= 175 mm do ponto mais baixo da estrutura lateral | atenuador em Y=190, limite Y=222.3 (ponto mais baixo 47.3) |
| `F.8.5.6.b` | Area de 200x200 do atenuador cruza o plano de 175 mm | bloco de Y=190 a 390, plano em 222.3 |
| `F.8.5.7.a` | Atenuador centrado lateralmente no anteparo frontal | de X=-125.0 a 125.0 |
| `F.8.2.2.b` | Perfil da placa anti-intrusao alcanca as dimensoes externas do anteparo | placa 390.4 x 354.4 contra anteparo 385.4 x 349.4 |
| `F.8.2.1.a` | Placa anti-intrusao de aco com 1,5 mm no minimo | 1.5 mm |
| `F.8.4.3.a` | Anteparo frontal com diagonal ou X-brace atravessando o vao inteiro | 2 diagonais, bitola B |
| `F.8.6.3.a / .b` | Prato do pedal em curso total a >= 25 mm da placa e da estrutura do anteparo | 107.3 mm ate tubo do anteparo frontal |
| `F.8.6.3.c` | Cilindro mestre (item nao esmagavel) a >= 25 mm da estrutura do anteparo | 32.3 mm (frente do mestre Z=-605) |
| `F.8.8.2` | Atenuador absorve 7350 J com desaceleracao media <= 20 g (300 kg a 7 m/s) | 17.8 g com 140 mm de curso |
| `Ergonomia (nao e regra)` | Cotovelo entre 100 e 130 graus para pilotos de 1,60 a 1,86 m | pior caso 128 graus em 1.60 m (ombro a 511 mm do volante) |
| `V.2.1.1 (acomodacao)` | Pedaleira ajusta o bastante para o quadril ficar fixo de 1,60 a 1,86 m | precisa de 116 mm, tem 120 mm (prato de Z=-465 a -350) |
| `Ergonomia (nao e regra)` | Cabeca descansa no head restraint com tombamento <= 25 graus | 1 graus com a espuma em Z=1000 |
| `T.2.3.1` | Posicao reclinada exige arnes de 6 ou 7 pontos | encosto a 40 graus -> arnes de 6 pontos |
| `T.2.6.2` | Espacamento dos cintos de ombro entre 175 e 235 mm, centro a centro | 200 mm |
| `T.2.7.2.a` | Cinto anti-submarino a no maximo 20 graus para tras da vertical | 10.0 graus, ancorado em Z=440 contra virilha em Z=420 |
| `T.2.7.2.a` | Espacamento do anti-submarino proximo de 100 mm | 100 mm |
| `T.2.4.3.b` | Orelhas de cinto com 1,6 mm de espessura no minimo | 1.6 mm |
| `T.2.8.6.a` | Head restraint a no maximo 25 mm das costas do capacete | 0 mm; capacete apoiado com as costas em Z=1000 e espuma em Z=1000 |
| `T.2.8.6.b` | Contato do capacete a >= 50 mm de qualquer borda do head restraint | 140 mm ate a borda |
| `T.2.8.7` | Espuma do head restraint: 38 mm de espessura, 150 mm de largura, 280 mm de altura | 38 mm x 200 x 280 (560 cm2) |
| `T.2.8 (espaco)` | Head restraint cabe entre o capacete e o santo antonio | sobram 69.3 mm atras da espuma |
| `T.2.8.5` | Head restraint fixado perto do topo E perto da base | 2 travessas, em Y=680 e 930 |
| `T.2.8.5 (alcance)` | As duas travessas alcancam o topo e a base do head restraint | encosto de Y=658 a 938; fixacao em 680 e 930 |
| `T.5.2.7.a` | Protetor da corrente 1: aco de 2,66 mm, sem alternativa | 2.66 mm |
| `T.5.2.7.b` | Protetor da corrente 1: largura >= 3x a da corrente | 70 mm contra 62.7 exigidos |
| `T.5.2.7.c` | Protetor da corrente 1 centrado na linha de centro da corrente | pinhao e coroa em X = 230 |
| `T.5.2.2.b/.c` | Protetor da corrente 1 cobre o circuito inteiro e desce abaixo da coroa | anel fechado de Y = 154 a 324; base da coroa em Y = 184 |
| `T.5.2.7.a` | Protetor da corrente 2: aco de 2,66 mm, sem alternativa | 2.66 mm |
| `T.5.2.7.b` | Protetor da corrente 2: largura >= 3x a da corrente | 70 mm contra 62.7 exigidos |
| `T.5.2.7.c` | Protetor da corrente 2 centrado na linha de centro da corrente | pinhao e coroa em X = 120 |
| `T.5.2.2.b/.c` | Protetor da corrente 2 cobre o circuito inteiro e desce abaixo da coroa | anel fechado de Y = 121 a 399; base da coroa em Y = 128 |
| `T.5.2.10.c` | Finger guard nao deixa passar objeto de 12 mm | furos de 10 mm |
| `T.5.2.9` | Parafusos dos protetores com 6 mm no minimo | M6 |
| `T.1.3.3` | Push rod: trecho dentro do cockpit coberto pela caixa | trecho X>=144 Y 489-545 Z -10-10 dentro da caixa X>=131 Y 477-608 Z -26-110 |
| `T.1.3.3` | Barra de direcao: fora do cockpit, nao exige abrigo | nao entra em |X| = 175 abaixo do teto do footbox |
| `T.1.3.3` | Balancim - braco do push rod: trecho dentro do cockpit coberto pela caixa | trecho X>=133 Y 515-577 Z -20-74 dentro da caixa X>=131 Y 477-608 Z -26-110 |
| `T.1.3.3` | Balancim - braco do amortecedor: fora do cockpit, nao exige abrigo | nao entra em |X| = 175 abaixo do teto do footbox |
| `T.1.3.3` | Balancim - eixo: fora do cockpit, nao exige abrigo | nao entra em |X| = 175 abaixo do teto do footbox |
| `T.1.3.3` | Balancim - braco da barra estabilizadora: fora do cockpit, nao exige abrigo | nao entra em |X| = 175 abaixo do teto do footbox |
| `T.1.3.3` | Amortecedor: fora do cockpit, nao exige abrigo | nao entra em |X| = 175 abaixo do teto do footbox |
| `T.1.3.3 / T.1.2` | Sanfona da cremalheira nao passa do diametro da carcaca | sanfona 45 mm, carcaca 45 mm |
| `T.1.2.3.f` | Capa da coluna cabe na faixa central de 50 mm liberada pela regra | 46 mm |
| `T.1.7.2` | Fechamento do assoalho vai da area dos pes ao corta-fogo | de Z = -653 a 1133 |
| `T.5.5.4.a` | Dois furos de 25 mm no ponto mais baixo do chassi | 2 furos de 25 mm em Y = 60 |
| `T.5.5.4.b` | Os furos ficam atras do piloto | furos em Z = 1080, quadril em Z = 450 |
| `T.1.8.1` | Corta-fogo atras do ancoradouro do cinto de ombro | painel em Z = 1133.5, ancoradouro em Z = 1120 |
| `T.1.8.1 (folga)` | Corta-fogo a frente do motor | motor comeca em Z = 1145.0, painel termina em 1134.2 |
| `T.1.8.2` | Corta-fogo alto o bastante para cortar a linha de visao do piloto | precisa Y = 605 (alvo: coroa 52T do diferencial), tem 680 |
| `Balanco de rolagem (nao e regra)` | Barra estabilizadora entrega a rigidez que molas.py pede | 180 N.m/grau contra 180 exigidos; barra macica de 14 mm com 279 mm livres |
| `Coerencia com molas.py` | Pega da bieleta no balancim no raio que a conta de rolagem assume | 75.0 mm; braco do amortecedor 74.6 mm |
| `Cinematica do balancim` | Pega da barra perpendicular ao eixo do balancim | componente axial +0.000 mm |
| `T.3.1.3` | Dois circuitos hidraulicos independentes | dois cilindros mestre com barra de balanco, um por circuito |
| `T.3.1.4` | Cada circuito com reserva de fluido propria | 2 reservatorios de 60 ml, separados |
| `T.3.1.9` | Nada do sistema de freio projeta abaixo da face inferior do chassi | ponto mais baixo do freio em Y = 237, chassi em Y = 60 |
| `T.3.4.2.b` | Luz de freio com 15 cm2 de area acesa no minimo | 18 cm2 (180 x 20 mm) |
| `T.3.4.3` | LEDs sem difusor a no maximo 20 mm um do outro | 18 mm |
| `T.3.4.4` | Linha unica de LEDs com 150 mm no minimo | 180 mm |
| `T.3.4.2.c` | Luz de freio entre a linha de centro de roda e o ombro do piloto | Y = 520, entre 260 e 548 |
| `T.3.4.2.c (lateral)` | Luz de freio aproximadamente na linha de centro lateral | centrada em X = 0 |
| `V.3.1.1 (dianteira)` | Curso util de roda de 50 mm no minimo, com o piloto sentado | +-25 mm = 50 mm totais, varridos em verificacao.py |
| `V.3.1.1 (traseira)` | Curso util de roda de 50 mm no minimo, com o piloto sentado | +-25 mm = 50 mm totais |
| `V.3.2.4` | Batente positivo de direcao, na cremalheira | curso do eixo limitado a +-32 mm (V.3.2.4.b permite na cremalheira) |

## Gabarito de secao interna (T.1.2)

O ensaio nao e uma cota, e um gabarito de 350 mm de altura que
ANDA de Z = 220 ate Z = -370.

- planos reprovando: **0**
- plano mais apertado: Z = -260, janela de **361 mm** (base em Y = 216), limitada por "Braco do arco frontal"
- folga sobre o exigido: **11.1 mm**

> [!danger] Margem de milimetros
> E por causa desses poucos milimetros que **todo painel e montado por FORA**
> do tubo em que se apoia. Chapa montada por dentro reprova o carro.

