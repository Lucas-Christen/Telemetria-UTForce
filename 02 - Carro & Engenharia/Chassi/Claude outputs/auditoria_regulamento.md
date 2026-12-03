# Auditoria de regulamento — FSAE Rules 2027 v1.0

Carro: FSAE EV, chassi treliça de aço, 1590 mm de entre-eixos, 328 kg com piloto.
Estado do CAD: chassi, suspensão dianteira e traseira, transmissão, direção e pedaleira modelados. Todo o resto não existe.

Três categorias:

- **REPROVA** — a geometria atual viola a regra, com número.
- **FALTA** — a regra exige algo que ainda não existe no projeto.
- **VERIFICAR** — não dá para afirmar com os dados atuais.

> Fases 1 e 2 do plano já foram executadas. Os itens 1.2, 1.3 e 1.4 abaixo estão **resolvidos** — ficam registrados como estavam, e o que foi feito está nos registros no fim do documento.

---

## 1. Os quatro problemas que mudam o projeto

### 1.1 O pack é alta tensão e está acima do limite de módulo

**EV.1.6** — *"The Tractive System is always High Voltage."* Não existe isenção por tensão baixa. Eu tinha assumido o contrário em sessões anteriores, e estava errado.

**T.9.1.1** — alta tensão é qualquer coisa acima de **60 V DC**. O pack 20S de Li-ion dá 72 V nominais e **84 V em plena carga**. É alta tensão.

Consequência: todo o EV.4 a EV.9 se aplica — AIRs, pré-carga, descarga, IMD, AMS, TSAL, TSMP, MSD, invólucros, cabo laranja, rótulos ISO 7010-W012.

**EV.5.1.1** — cada módulo, no máximo: 120 V, **6 MJ**, **12 kg**.

| | energia | massa |
|---|---|---|
| pack inteiro (84 V × 44 Ah) | 13,31 MJ | 34 kg |
| por caixote atual (20S10P) | 6,65 MJ | 17 kg |
| limite | 6,00 MJ | 12 kg |

**REPROVA nas duas contas.** Mínimo de **3 módulos** por energia e 3 por massa. Os dois caixotes atuais (Z=1470 a 2007, Y=85 a 175) têm de virar pelo menos três, ou ganhar Maintenance Plugs (EV.5.3) que dividam o pack fisicamente.

### 1.2 O footbox é baixo demais para o gabarito de seção interna — RESOLVIDO na Fase 2

**T.1.2.2.b** — o gabarito de **350 × 360 mm** tem de passar até 100 mm atrás da face do prato mais traseiro.

Altura livre no corredor |X| ≤ 175 mm: **265 mm**, contra 360 exigidos. O footbox tinha 270 a 290 mm de altura livre em todo o comprimento.

**T.1.2.1 / T.1.2.2.b** — a carcaça da cremalheira (Ø45) também atravessava a seção, dentro do trecho obrigatório.

### 1.3 As pernas do piloto passam acima da tubulação estrutural — RESOLVIDO na Fase 2

**T.1.3.2** — com os pés nos pedais, nenhuma parte das pernas à frente do arco frontal pode passar acima ou fora da tubulação estrutural.

Joelho do manequim em (49; 445; 95), teto do footbox em Y=360. **Excesso de 85 mm.**

### 1.4 O piloto está perto demais dos pedais — RESOLVIDO na Fase 1

**F.5.6.6** — o centro do círculo inferior de 200 mm do gabarito de piloto tem de ficar a **no mínimo 915 mm** da face traseira dos pedais.

Quadril em Z=450, face do prato em Z=−398 → **848 mm**. Faltavam 67 mm.

---

## 2. Estrutura — seção F

| | artigo | achado |
|---|---|---|
| REPROVA | F.6.6.2.b | O suporte **inferior** do braço do santo antônio (R_T → MH_B) foi removido do projeto. A regra exige dois membros triangulados por lado, um superior e um inferior, o inferior ligado ao nó do side impact inferior. Só existe o superior (R_T → MH_SIM). |
| REPROVA | F.6.6.3 | Sem o tubo inferior, não há como miterar o pé do braço ao suporte inferior para caminho de carga contínuo. |
| REPROVA | F.11.3.4 | Sem aquele membro, o quadrilátero MH_B–MH_SIM–R_T–R_B (910 mm de vão) fica sem diagonal em vista lateral: o anteparo traseiro não tem caminho triangulado até o santo antônio. |
| REPROVA | F.11.3.2 | Topo do tubo superior do anteparo traseiro em Y=392,7. Zona do side impact superior vai até Y=392,3 (ponto mais baixo do chassi 47,3 + 345). **Ultrapassa 0,4 mm.** |
| REPROVA | F.11.2.1 / F.11.2.3 | Entre Z=1450 e 1900 não há tubo lateral nenhum entre Y≈79 e Y≈346: a lateral do pack fica sem proteção equivalente ao side impact. |
| REPROVA | F.5.16 / F.11.2.4 | O motor (Ø230, Y=80 a 310, Z=1060 a 1440) exige estrutura totalmente triangulada. A baia lateral Z=1120 a 1450 é um quadrilátero sem diagonal em vista lateral. |
| VERIFICAR | F.11.4.2 | Folga recomendada de 25 mm do pack às estruturas de impacto: **10,3 mm atrás** e **6,1 mm na lateral**. |
| VERIFICAR | F.3.4.1.a | Tubo A (25,4 × 2,4) dá 173,4 mm² contra o mínimo de 173 mm² — margem de 0,23%. Depende da tolerância de parede do fornecedor. |
| VERIFICAR | F.5.2.3.c | Conferir se os tubos de apoio de quebra têm o mesmo diâmetro **e** a mesma espessura do membro apoiado. Há apoios em bitola C sustentando membros em bitola A e D. |
| FALTA | F.2.2.1 | SES. Sem ela nenhuma equivalência (bitolas D e E, anteparo traseiro, pack) é aceita. |
| FALTA | F.8.1.1 / F.8.2.1 | Atenuador de impacto e placa anti-intrusão. |
| FALTA | F.8.8.1 | Relatório IAD e o ensaio correspondente. |
| FALTA | F.10 (todo) | Caixa do pack: piso 1,25 mm aço, paredes 0,9 mm, material não inflamável, paredes internas separando módulos, tampas com travamento positivo, prova de 40 g / 40 g / 20 g, e **8 pontos de fixação** para 15 kN cada. |

---

## 3. Cockpit, piloto e controles — seção T

| | artigo | achado |
|---|---|---|
| ~~REPROVA~~ | T.1.2.3.f | Resolvido na Fase 2: o apoio da coluna virou montante único em X=0. |
| FALTA | T.1.3.3 | Proteção sólida sobre tudo que se mexe entre o arco frontal e 100 mm atrás dos pedais: cremalheira, barras de direção, amortecedores, balancins, push rods. |
| FALTA | T.1.4.1.c | Batente positivo no acelerador. |
| FALTA | T.1.5.1 | Assento. |
| FALTA | T.1.6 / T.1.8 | Isolamento térmico e corta-fogo. Sendo EV com lítio, o corta-fogo tem de ser de alumínio e aterrado. |
| FALTA | T.1.7.1 | Floor closeout. |
| FALTA | T.2.2 a T.2.9 | Cintos (com 35° de encosto é posição reclinada → exige 6 ou 7 pontos), orelhas de cinto para 15 kN / 30 kN, head restraint e sua fixação para 900 N, acolchoamento SFI 45.1 no santo antônio. |

---

## 4. Freios e acelerador — T.3, T.4, EV.4

O que está desenhado passa: T.3.1.3 (dois circuitos), T.3.1.9 (nada abaixo do assoalho), T.3.2.2 (alavanca 25×3, margem 2,74× a 2000 N). O resto não existe.

| | artigo | achado |
|---|---|---|
| FALTA | T.3.1.4 | Reservatórios independentes por circuito. |
| FALTA | T.3.1.7 / T.3.1.8 | Linhas de freio e scatter shields do sistema de freio. |
| FALTA | T.3.3 | BOTS. |
| FALTA | T.3.4 | Luz de freio. |
| FALTA | T.4.2.1.a | Duas molas de retorno no acelerador, cada uma capaz sozinha. |
| FALTA | T.4.2.3 a T.4.2.9 | Funções de transferência distintas dos dois APPS, pull-up/pull-down, corte em 100 ms por implausibilidade, conector destacável para inspeção. |
| FALTA | T.4.3 / EV.4.6 / EV.4.7 | **BSE** (sensor de pressão ou curso no freio) e a checagem de plausibilidade APPS/freio. Não existe nada. |
| VERIFICAR | T.3.1.2.c / IN.14.1 | Travar as quatro rodas. Faltam diâmetro e largura do tambor, μ da lona e área do cilindro de roda. Com razão 3,25:1 e dois mestres de 15,88 mm dá 164 bar a 2000 N — o número de entrada existe, o de saída não. |
| VERIFICAR | T.3.2.4 | Sendo EV: os primeiros 90% do curso podem ser regeneração, mas o restante tem de acionar o hidráulico diretamente. Estratégia não definida. |

---

## 5. Transmissão — T.5

| | artigo | achado |
|---|---|---|
| FALTA | T.5.2 | Scatter shields das duas correntes: chapa de aço de **2,66 mm** mínimo, largura de 3× a da corrente, centrada, nos dois estágios (13/26 e 13/52). |
| FALTA | T.5.2.10 | Finger guards sobre o que gira com o carro parado; malha que barre objeto de 12 mm. |
| FALTA | T.5.5.4 | Dois furos de inspeção de 25 mm no ponto mais baixo do chassi e atrás do piloto. |
| VERIFICAR | T.5.3.1 | Carcaça do motor: mínimo 2,0 mm em aço ou 3,0 mm em alumínio. Espessura da carcaça 112 do WEG desconhecida. |
| VERIFICAR | T.5.6.1 | O diferencial de motocarga tem lubrificante e provavelmente respiro → pode exigir catch can. |

---

## 6. Sistema elétrico — seção EV

Nada disto existe. É a maior lacuna do projeto e a que tem mais itens obrigatórios.

**Documentação:** ESF (EV.2.1) com Component Data Sheets.

**Pack:** container conforme F.10, ventilação e válvula de alívio (EV.4.3.3 a EV.4.3.5), rótulos ISO 7010-W012 + "Always Energized" + "High Voltage" (EV.4.3.6), material não inflamável entre módulos e sobre cada módulo — ar não vale (EV.5.2.3), sem solda no caminho de alta corrente (EV.5.2.4), Maintenance Plugs (EV.5.3).

**Corte e proteção:** dois AIRs normalmente abertos nos dois polos + fusível principal (EV.5.4), MSD acima de 350 mm do solo (EV.5.5 — e o pack está a 85–175 mm, então o MSD não pode ficar nele), pré-carga a 90% da tensão antes de fechar o segundo AIR (EV.5.6.1), descarga sempre ativa aguentando 84 V por 15 s (EV.5.6.3), proteção individual de sobrecorrente **em cada um dos 20 grupos paralelos** (EV.7.6.3).

**Medição e sinalização:** Voltage Indicator (EV.5.7), dois TSMP com resistor de 5 kΩ (EV.5.8), TSAL verde/vermelho no ponto mais alto (EV.6.1), duas Ready to Move âmbar a no máximo 150 mm do topo do santo antônio (EV.6.2), lamp check (EV.6.3).

**Isolamento:** tampas rígidas não condutivas à prova de dedo de teste (EV.7.1), cabo dimensionado e marcado para ≥90 °C (EV.7.3), conduíte ou cabo laranja ancorado para 200 N entre pack (Z=1470) e inversor (Z=1250) (EV.7.3.4), travamento positivo nas conexões de alta corrente — arruela de pressão e Loctite não valem (EV.7.4.3), separação galvânica TS/GLV (EV.7.5), aterramento de tudo a menos de 100 mm do TS com <300 mΩ (EV.7.7).

**Shutdown:** circuito em série com AMS, IMD, BSPD, interlocks, GLVMS, TSMS, três botões e BOTS (EV.8.1). AMS com sensor de temperatura em **no mínimo 20% das 400 células, ou seja 80 células** (EV.8.5). IMD aprovado com resposta ≥500 Ω/V → **≥42 kΩ a 84 V** (EV.8.6). BSPD não programável (EV.8.7). Duas master switches: GLVMS vermelha "LV" e TSMS laranja "TS", ambas >50 mm (EV.8.9). Três botões: dois de ≥40 mm atrás do santo antônio e um de ≥24 mm no cockpit (EV.8.10).

**Energia e operação:** Energy Meter no caminho de toda a potência do TS (EV.3.2), Ready to Drive com freio pressionado e som de 1 a 3 s a ≥80 dBA (EV.10.6 / EV.10.7), carregador com seu próprio shutdown (EV.9), hand cart para o pack (EV.4.10).

---

## 7. Equipamento do veículo — VE

| | artigo | achado |
|---|---|---|
| FALTA | VE.1.1 / VE.1.2 | Números do carro em três locais, 150 mm de altura; nome da escola ≥50 mm. |
| FALTA | VE.1.4 | Área livre de 250 × 200 mm no topo do nariz para o adesivo de inspeção. |
| FALTA | VE.1.5 | Transponder e sua fixação. |
| FALTA | VE.2.1 | **Jacking point** traseiro: tubo laranja de 25 a 30 mm, 280 mm expostos, acesso traseiro livre de 300 mm. A traseira está ocupada pelos caixotes do pack até Z=2007, que é 417 mm atrás do eixo. |
| FALTA | VE.2.2 | Push bar removível. |
| FALTA | VE.2.3 / VE.2.4 | Dois extintores de 0,9 kg 10BC, dois pares de luvas de AT e multímetro. |
| FALTA | VE.3 | Equipamento do piloto inteiro. |

---

## 8. Dinâmica e rodas — V

| | artigo | achado |
|---|---|---|
| VERIFICAR | V.3.1.1 | A regra pede **50 mm de curso útil na roda com o piloto dentro**. O projeto tem ±25 mm; confirmar que é curso de roda e não de amortecedor. |
| FALTA | V.3.2.4 | Batentes positivos de direção e batentes de curso da suspensão. |
| VERIFICAR | V.3.2.5 | Folga total da direção <7° no volante. Coluna reta de 647 mm com apoio intermediário; falta medir. |
| VERIFICAR | V.3.1.5 / V.3.2.9 | Terminais rotulares em duplo cisalhamento ou capturados por arruela maior. Não especificado em nenhum braço. |
| FALTA | V.4.2.1 | Sistema de fixação da roda; se for porca única, falta o dispositivo de retenção. |
| FALTA | V.4.3.2 | Jogo de pneus de chuva com 2,4 mm de sulco. |
| VERIFICAR | V.2.2 | Campo de visão de 100° para cada lado, e espelhos. |

---

## 9. O que passa, e com que margem

| ensaio | valor | limite | margem |
|---|---|---|---|
| IN.11.2.2 tilt 60° (piloto 68 kg) | 62,4° | 60° | 2,4° |
| IN.11.2.2 tilt 60° (piloto 95 kg) | 61,9° | 60° | 1,9° |
| T.1.4.4 volante abaixo do arco frontal | Y=638 | Y=660 | 22 mm |
| T.3.2.2 alavanca do pedal a 2000 N | 111 MPa | 305 MPa | 2,74× |
| Casos de serviço da suspensão | — | margem 1,5× | 1,50× |

O tilt test é o mais apertado. O CG máximo admissível é 326 mm e o carro está em 296. Qualquer coisa que suba o CG — carenagem alta, pack reposicionado, arco de segurança mais pesado — come essa margem depressa.

---

## 10. Submissões pré-competição — PS

Nenhuma preparada.

- SES em XLSX (F.2.1) — Tech, −20 pts/24 h, motivo de remoção se não submetida
- ESF em XLSX + Component Data Sheets (EV.2.1) — Tech
- Formulários de Electrical Systems Officer e Advisor (AD.5.2 / AD.5.3) — Tech
- Cost Report e Cost Addendum (S.3.4 / S.3.7) — Other, zero no evento se faltar
- Design Briefing, Vehicle Drawings, Design Spec Sheet (S.4.3 a S.4.5) — Other
- Impact Attenuator Data (F.8.8.1)

---

## Resumo

**12 reprovações de geometria** na auditoria original. Quatro exigiam mudança estrutural: altura do footbox (duas regras distintas), recuo do assento, divisão do pack e recolocação do suporte inferior do braço do santo antônio. As três primeiras de cockpit já foram feitas nas Fases 1 e 2.

**A seção EV é a maior lacuna** — nenhum dos cerca de 40 itens obrigatórios existe, e a premissa de que 72 V não é alta tensão estava errada.

**A margem do tilt test é de 1,9°** com o piloto mais pesado. É o ensaio que menos folga tem.

---

# Plano de correção — parte mecânica

Ordem obrigatória: cada fase fixa cotas de que a seguinte depende.

## Fase 0 — instrumentar antes de cortar tubo

Acrescentar ao `check_rules.py`: varredura do corredor do gabarito ao longo de Z (T.1.2.2), ângulos de cinto em função do quadril (T.2.5/T.2.6), dois suportes do braço do santo antônio (F.6.6.2), proteção lateral do pack (F.11.2), triangulação das baias do motor e do anteparo traseiro (F.5.16 / F.11.3.4), folgas de 25 mm do pack (F.11.4.2), curso de 50 mm na roda (V.3.1.1).

Conferir a área do tubo A contra os 173 mm² de F.3.4.1 com a tolerância real do fornecedor, e se todo tubo de apoio de quebra tem mesmo diâmetro **e** mesma parede do membro apoiado (F.5.2.3.c).

*Parcialmente feito: T.1.2.2 virou `gabarito.py`, e F.5.6.6, T.1.3.2, T.3.1.9 e T.3.2.2 entraram no `check_rules`.*

## Fase 1 — posição do piloto (F.5.6.6) — **FEITA**

## Fase 2 — corredor do gabarito e pernas — **FEITA**

## Fase 3 — estrutura traseira

Independente das duas primeiras.

**3.1** Repor o suporte inferior do braço do santo antônio (R_T → MH_B), removido antes para matar um cruzamento. Sem ele caem F.6.6.2.b, F.6.6.3 e F.11.3.4. Resolver o cruzamento com tubo curvado ou dois tubos, que F.6.6.2.c permite.
**3.2** Triangular a baia do motor, Z=1120 a 1450 (F.5.16 / F.11.2.4).
**3.3** Proteção lateral do pack entre Z=1450 e 1900 (F.11.2.1 / F.11.2.3).
**3.4** Baixar 0,4 mm o tubo superior do anteparo traseiro (F.11.3.2).
**3.5** Folgas de 25 mm do pack (F.11.4.2) — resolve junto com a Fase 4.

## Fase 4 — pack em três módulos

Depois da Fase 3, que define o envelope. Máximo 6 MJ e 12 kg por módulo; hoje são dois de 6,65 MJ e 17 kg. Três dá 4,44 MJ e 11,3 kg — pouca folga, considere quatro. Caixa conforme F.10, com oito pontos de fixação para 15 kN cada, que entram na treliça.

## Fase 5 — estrutura de impacto frontal

Depois da Fase 2, que congela o anteparo. Atenuador e placa anti-intrusão (F.8.1, F.8.2), ensaio e relatório IAD (F.8.8) — esse tem prazo próprio, comece cedo.

## Fase 6 — piloto

Depois da Fase 1. Assento, cintos de 6 ou 7 pontos (posição reclinada), orelhas para 15 kN / 30 kN com 1,6 mm, head restraint com fixação para 900 N, acolchoamento SFI 45.1 de 12 mm.

## Fase 7 — proteções

Scatter shields de 2,66 mm com 3× a largura da corrente (T.5.2.7), finger guards (T.5.2.10), proteção sólida sobre tudo que se mexe entre o arco frontal e 100 mm atrás dos pedais (T.1.3.3), assoalho fechado com os dois furos de 25 mm (T.1.7, T.5.5.4), corta-fogo (T.1.8).

## Fase 8 — fechar freio, direção e suspensão

Reservatórios e linhas, suporte do BOTS e da luz de freio, batentes de direção e de curso (V.3.2.4), terminais rotulares em duplo cisalhamento (V.3.1.5), fixação de roda (V.4.2.1), barra estabilizadora dianteira. Confirmar que os ±25 mm são curso de roda e não de amortecedor (V.3.1.1).

## Fase 9 — equipamento e submissões

Jacking point traseiro — conflita com os caixotes do pack, resolva junto da Fase 4. Push bar, números, nome da escola, área de 250 × 200 mm no nariz. SES com a geometria final.

## Vigiar o tempo todo

Tilt test. Margem de 1,9° com piloto de 95 kg; CG máximo 326 mm. As Fases 2, 3 e 5 sobem peso. Rode `massas.py` depois de cada fase e pare se o CG passar de 320.

---

# Registro da Fase 1 — executada

## A primeira tentativa falhou, e por quê

O plano dizia para recuar o assento 67 mm (Opção A) em vez de avançar o anteparo (Opção B), porque na Opção B o alvo do gabarito de seção interna anda junto com os pedais e piora a Fase 2.

Recuei o banco. F.5.6.6 passou (915 mm exatos) e T.2.5.4 quebrou — a travessa do cinto subabdominal em Z=500 ficou à frente do quadril e o ângulo foi para 98,6°, contra os 60 a 80 exigidos. Movi a travessa para Z=560, que dá 73,7°. As duas regras passaram.

Mas o capacete foi junto com o quadril. Com 35° de encosto, o centro do capacete anda 0,574 mm por mm de quadril:

| quadril | costas do capacete | face do santo antônio | folga |
|---|---|---|---|
| Z=450 | Z=1042 | Z=1107,3 | **+65,6 mm** |
| Z=527 | Z=1119 | Z=1107,3 | **−11,4 mm** |

A cabeça do piloto entra 11,4 mm dentro do santo antônio. T.2.8.7.b pede 38 mm só de espuma de head restraint, mais o suporte — o banco só poderia recuar uns 6 mm antes de estourar isso.

Recuar o santo antônio não resolve: ele está em Z=1120 e o motor atravessado ocupa de Z=1135 a 1365.

**Opção A está morta.** O head restraint já era a restrição binding e eu não tinha visto porque ele estava como aviso, não como reprovação.

## O que foi feito

Opção B: o anteparo frontal e a baia da pedaleira avançaram **80 mm**.

| | antes | depois |
|---|---|---|
| anteparo frontal Z_FBH | −560 | −640 |
| travessão dianteiro da pedaleira Z_PD_F | −500 | −570 |
| travessão traseiro da pedaleira Z_PD_R | −290 | −360 |
| pivô dos pedais Z_PIV | −420 | −492 |
| face do prato | −398 | −470 |
| frente dos cilindros mestre | −545 | −617 |

Quadril fica em Z=450. Distância do gabarito: **920 mm** contra 915 exigidos.

O manequim de perna do `check_rules` passou a derivar o tornozelo do prato do pedal em vez de coordenada absoluta — fixo, a checagem mentiria assim que a pedaleira andasse de novo.

## Validação

| verificação | resultado |
|---|---|
| F.5.6.6 quadril ao prato | **920 mm** (exige 915) |
| T.2.5.4 ângulo do cinto subabdominal | 66,1°, travessa de volta em Z=500 |
| T.2.8 folga do head restraint | +65,6 mm, aviso removido |
| T.3.1.9 nada do freio abaixo do assoalho | peça mais baixa Y=198,8, assoalho Y=179,1 |
| frente do mestre ao anteparo | 23 mm |
| check_rules | 71 aprovações, 2 reprovações (ambas da Fase 2) |
| interferência volumétrica | nenhuma peça nova colide |
| casos de serviço | margem mínima 1,51×, nenhum tubo mudou de bitola |
| rigidez torcional | 3027 N·m/grau (era 2972) |
| massa | 327,6 kg (+0,6) |
| CG | 295 mm, 42% dianteira (inalterado) |
| tilt IN.11.2 | 62,4° |

## Custo

80 mm de balanço dianteiro. Com o atenuador de 200 mm, o nariz vai a **840 mm à frente do eixo dianteiro**. Treliça subiu 0,6 kg.


---

# Registro da Fase 2 — executada

## Como o ensaio foi medido

T.1.2 não é uma cota, é um gabarito que **anda**: entra atrás do ponto mais traseiro da coluna e é empurrado até 100 mm atrás da face do prato, podendo subir e descer no caminho. A pergunta certa é se existe janela livre de 350 × 360 em **cada plano** do trajeto, não qual a altura livre num ponto.

Escrevi `gabarito.py` para isso. Ele usa as duas licenças que o regulamento dá: chanfro de 50 mm nos cantos, e a faixa central de 50 mm por onde T.1.2.3.f deixa componentes passarem — é por ela que a coluna de direção, em X=0, não conta como obstáculo.

Uma armadilha: na primeira versão a janela flutuava no ar acima do footbox, onde não há tubo nenhum, e o ensaio "passava". Limitei a busca ao envelope real da estrutura.

Ponto de partida: **reprovado em 30 planos**, pior janela de 162 mm em Z=−230.

## O que foi mudado

| # | mudança | motivo |
|---|---|---|
| 2.1 | topo do anteparo de Y=470 para **524** | máximo que F.8.4.3 permite com a base presa em 200 por F.8.5.6.a |
| 2.2 | suporte superior do anteparo passa a terminar em **Y=474** (nó próprio, FB_S) | levá-lo a 524 o inclinava 54 mm a mais e ele cortava o push rod em 4,3 mm; 474 é o limite inferior de F.6.2.3.a |
| 2.3 | **diagonal do teto do footbox removida**, triangulação passou para o plano lateral (FH_SIM → FB_T) | qualquer diagonal no plano de cima atravessa a linha de centro; no plano lateral os tubos correm em X>175, fora do corredor |
| 2.4 | **as duas travessas do plano Z=−120 removidas**, trocadas por tirantes de cada lado (DB_C→FB_T e DB_C→FS_T) | atravessavam a linha de centro no meio da janela |
| 2.5 | apoio da coluna vira **montante único em X=0** | o V abria até ±55 e T.1.2.3.f só libera |X|≤25 |
| 2.6 | cremalheira de Y=210,755 para **194** | é o único item que cruza a linha de centro dentro do corredor; a janela tem de nascer acima dela |
| 2.7 | braço de direção da manga acompanha, com **5° de rotação** e seção própria de 24 mm | mantém bump steer e Ackermann; a seção de 40 mm da manga era representação, não peça |

## Duas tentativas que não vingaram

**Longarina superior nova no topo do footbox.** Criei um nó em Y=565 no arco frontal e levei dois tubos até lá. Os dois entraram no disco que o balancim varre — eixo em (200; 560; 60), raio 90 mm — e cortaram o braço do amortecedor em 14,8 e 10,8 mm. Quem já faz o teto estrutural ali é o **braço do arco frontal**, que passa a 107 mm do eixo do balancim, 17 mm fora do disco. Ele sozinho basta.

**Cremalheira a 154 mm.** Foi o que o teto pedia *enquanto a diagonal do teto ainda existia*. Removida ela, o teto subiu 43 mm e a cremalheira pôde ficar 34 mm mais alta. Isso importa: a 154 o braço de direção ficava a 13 mm da rótula inferior e batia na bandeja e no push rod em até 27 mm. A 194 fica a 53 mm.

## Um erro de medição que escondia o problema

`verificacao.py` lia a rótula externa da direção do arquivo Lotus original, não de `susp_def`, onde ela é recalculada quando a cremalheira muda de altura. Com a cremalheira em 194 e a rótula ainda em 214, o bump steer medido dava **−0,133 °/mm** para uma geometria que não existia. O valor real era +0,005.

Mesma classe do erro do amortecedor em sessões anteriores: leitura dupla da mesma grandeza.

## Validação

| verificação | antes da Fase 2 | depois |
|---|---|---|
| T.1.2.2.b gabarito | reprovado em 30 planos | **aprovado em todo o trajeto** |
| T.1.3.2 pernas | +79 mm de excesso | **−156 mm** (folga) |
| T.1.2.3.f faixa central | apoio a ±55 | **±0** |
| check_rules | 71 aprovações, 2 reprovações | **73 aprovações, 0 reprovações** |
| bump steer dianteiro | +0,007 °/mm | **+0,0044 °/mm** |
| Ackermann | 104% | **105%** |
| colisões com peça móvel | 0 | **0** |
| folga mínima dianteira | 1,0 mm | 0,8 mm |
| margem nos casos de serviço | 1,51× | **1,50×** |
| bitolas alteradas | — | nenhuma |
| rigidez torcional | 3027 N·m/grau | **2674 N·m/grau** |
| massa | 327,6 kg | **328,4 kg** |
| CG | 295 mm | 296 mm |
| tilt IN.11.2 | 62,4° | 62,4° |

## Custo

**Torção caiu 12%**, de 3027 para 2674 N·m/grau. É o preço das três travessas que atravessavam a linha de centro e saíram. Continua bem acima do que um FSAE precisa, mas é a conta a vigiar se mais alguma coisa tiver de sair dali.

Massa subiu 0,8 kg.

## Fica pendente da Fase 2

Um par apertado de 0,8 mm entre o push rod e a diagonal lateral nova do footbox. Positivo, mas é a menor folga do carro.

E um par que declarei como junta, não como choque: o braço de direção da manga cruza o push rod a 22 mm do centro da rótula inferior, dentro do bloco usinado. Na peça real o braço é uma chapa numa face e a orelha do push rod na outra. Está nomeado em `verificacao.py`, não escondido por tolerância.

---

# Registro da Fase 3 — executada

## Primeiro, três verificações que não existiam

As três reprovaram a geometria de antes, e são o critério de pronto da fase. Duas delas eu tive de apertar depois de escrever, porque na primeira versão aprovavam coisa errada:

**F.5.16 / F.11.2.4** — a baia do motor tem de ser totalmente triangulada em vista lateral. Primeira versão aceitava qualquer diagonal cruzando o plano Z, e o braço do santo antônio, que passa lá em cima a Y=700–900, contava como triangulação de uma baia que na altura do motor estava vazia. Agora a diagonal só vale se cruzar dentro da faixa Y 40–330. Também limitei a busca a X>240: a amarração do contra-eixo corre por dentro, em X=160, e proteção contra impacto **lateral** só vale o que está na lateral.

**F.11.2.1 / F.11.2.3** — a checagem antiga contava membros pelo ponto **médio**, então aceitava tubos que nem chegavam à faixa do pack. Em Z=1800 ela via três membros: dois em Y=60, a mesma altura, e um em Y=372, lá em cima. Isso não é um side impact, é um vão aberto de 300 mm ao lado das células. Agora exige as três coisas que F.6.4 pede — membro baixo, membro na altura de F.11.2.3, e diagonal cruzando dentro da faixa.

**F.6.6.2** — busca por **caminho** de até três tubos do pé do braço até cada nó, porque F.6.6.2.c permite membro em mais de um tubo.

## As mudanças

| # | mudança |
|---|---|
| 3.1 | suporte inferior do braço do santo antônio reposto, em dois tubos com cotovelo em (300; 205; 1600), mais uma vertical curta de apoio da quebra |
| 3.2 | a baia do motor ganha sua diagonal do próprio trecho dianteiro desse suporte |
| 3.3 | longarina superior do pack estendida de Z=1730 a 1900, mais três diagonais laterais |
| 3.4 | topo do anteparo traseiro de Y=380 para **379** |

## Quatro rotas descartadas no caminho

O suporte inferior tinha sido removido numa sessão anterior porque o tubo reto R_T→MH_B cruzava Y=260 dentro do curso do eixo. Reconstruí-lo custou quatro tentativas:

**Tubo reto.** Cruza o semi-eixo em Z=1594 por −8 mm. A nota antiga estava certa.

**Cotovelo baixo em (302; 130; 1720).** O trecho da frente ficava quase paralelo à longarina do assoalho e se sobrepunha a ela por 115 mm, 6547 mm³.

**Cotovelo alto em (298; 300; 1400).** Livrava o semi-eixo, mas saía de R_T quase paralelo ao suporte **superior** — 5° de divergência, 9802 mm³ de sobreposição entre os dois.

**Cotovelo em (299; 240; 1430).** Pior de todos: o trecho de trás atravessava Y=274 exatamente em Z=1589, dentro do semi-eixo, −25 mm.

O que funciona é passar **por baixo** do semi-eixo e subir depois dele: cotovelo em (300; 205; 1600), 24 mm abaixo do tubo do semi-eixo, cruzando Y=260 só em Z=1681, 91 mm atrás do eixo. A sobreposição com a longarina caiu para 47 mm do nó — um fishmouth normal.

A quebra precisou de tubo de apoio no plano (F.5.2.3): uma vertical de 145 mm até a longarina do assoalho, que de quebra vira mais um membro da proteção lateral do pack.

## Um detalhe que custou uma iteração

A primeira longarina superior traseira do pack foi posta em Y=240, no prolongamento da longarina dianteira. Ela passava a 20 mm do semi-eixo: **−23,7 mm** em Z=1590. A solução foi ver que a *longarina inferior dos pivôs* já corre em Y=168–175 de Z=1450 a 1730 — exatamente a altura que F.11.2.3 pede — e que o trecho faltante era só de 1730 para trás, atrás do eixo, onde não há semi-eixo nenhum.

## Validação

| verificação | antes da Fase 3 | depois |
|---|---|---|
| F.6.6.2 apoio inferior do braço | ausente | **dois tubos + apoio da quebra** |
| F.6.6.3 / F.11.3.4 | caíam junto | **resolvidos** |
| F.5.16 / F.11.2.4 baia do motor | 2 planos sem diagonal | **triangulada** |
| F.11.2.1 / F.11.2.3 lateral do pack | 24 planos fracos | **coberta de ponta a ponta** |
| F.11.3.2 topo do anteparo traseiro | 392,7 (zona acaba em 392,3) | **391,7** |
| check_rules | 72 aprovações, 3 reprovações | **75 aprovações, 0 reprovações** |
| colisões com peça móvel | 0 | **0** |
| margem nos casos de serviço | 1,50× | **1,62×** |
| bitolas alteradas | — | torre do amortecedor traseiro A → D |
| rigidez torcional | 2674 N·m/grau | **2971 N·m/grau** |
| massa | 328,4 kg | **333,6 kg** |
| CG | 296 mm | 298 mm |
| tilt IN.11.2 | 62,4° | 62,2° |

## Custo

**+5,2 kg** e **+2 mm de CG**. A torção voltou a 2971 N·m/grau, recuperando quase tudo o que a Fase 2 tinha tirado — as diagonais traseiras novas compensam as travessas que saíram do footbox.

Nós cruzados no chassi subiram de 28 para 37. São todos mid-span, fabricáveis com corte e solda topo a topo, e entram na mesma conta que os anteriores na SES.

A barra estabilizadora dianteira subiu de 157 para **160 N·m/grau** com o carro mais pesado: 14 mm maciça, 315 mm livres.

## Margem do tilt

62,2° contra 60° exigidos. CG em 298 mm, máximo 326. Restam **28 mm de CG** para as Fases 4 a 9, que ainda vão somar caixa do pack, atenuador, assento, cintos e proteções.

---

# Registro da Fase 5 — executada

*A Fase 4 (pack em três módulos) foi adiada a pedido; é ajuste elétrico e não trava as seguintes.*

## A decisão de projeto

F.8.4.1 dá duas saídas: comprar o **atenuador padrão** do site do evento, que dispensa ensaio — F.8.8.3 pede só fotos e a nota fiscal — ou projetar e **ensaiar** um próprio. O padrão é o caminho barato e continua disponível; a geometria desenhada é compatível com ele. O que está no CAD é um bloco de espuma dimensionado pelos requisitos funcionais, porque é ele que define o envelope do nariz. Trocar depois pelo padrão só muda as cotas do bloco.

## Dimensionamento pelo requisito funcional (F.8.8.2)

A regra fixa o cenário: **300 kg a 7,0 m/s**, o que dá 7350 J, com desaceleração média de no máximo 20 g. Os 300 kg são referência da regra, não a massa real do carro.

| | |
|---|---|
| energia a absorver | 7350 J |
| curso de esmagamento | 140 mm (70% de 200) |
| força média | 52,5 kN |
| desaceleração média | **17,8 g** (máximo 20) |
| tensão de esmagamento necessária | 1,05 MPa na área de 250 × 200 |

Bloco de **250 × 200 × 200 mm**, base em Y=190, de Z=−664,2 a −864,2.

## Posição (F.8.5.6)

O ponto mais baixo da estrutura lateral inferior está em Y=47,3, então o plano da regra fica em **Y=222,3**. Duas exigências, e as duas fecham: a aresta inferior dianteira em Y=190 está abaixo do plano (F.8.5.6.a), e sendo custom, a área de 200 × 200 cruza o plano com os 250 mm de largura inteiros (F.8.5.6.b).

## Placa anti-intrusão

Aço de **1,5 mm** (F.8.2.1.a). Fixação aparafusada, então F.8.2.2.b manda o perfil alcançar as dimensões **externas** do anteparo em toda a volta: anteparo 385,4 × 349,4, placa **390,4 × 354,4**.

## X-brace do anteparo

O perfil externo do anteparo é 385,4 × 349,4 mm — passa por **0,6 mm** dos 350 que disparam F.8.4.3. Meio milímetro não é margem, e o atenuador padrão de favo dispara a mesma regra sozinho. Pus as duas diagonais, bitola B. Custa um tubo e tira o assunto da mesa nos dois casos.

## O anteparo teve de andar outros 10 mm

F.8.6.3 pede **25 mm** entre a pedaleira e toda a estrutura do anteparo, e entre ela e os itens não esmagáveis — a regra cita cilindros mestre nominalmente. A frente do cilindro mestre estava a **10,3 mm** da face traseira do tubo do anteparo.

Mexer no pivô dos pedais não dava: é ele que sustenta os 920 mm de F.5.6.6. Então 10 mm vieram do anteparo (Z_FBH −640 → **−650**) e o resto de encurtar o conjunto mestre, de 125 para 113 mm (pushrod 30→25, corpo 95→88). Folga final: **32,3 mm**.

## Validação

| verificação | resultado |
|---|---|
| F.8.4.2 dimensões do atenuador | 250 × 200 × 200 (mínimos 200 / 100 / 200) |
| F.8.5.6.a aresta inferior | Y=190, limite 222,3 |
| F.8.5.6.b área de 200×200 no plano | bloco de Y=190 a 390 |
| F.8.5.7.a centrado no anteparo | X −125 a +125 |
| F.8.2.1.a espessura da placa | 1,5 mm de aço |
| F.8.2.2.b perfil da placa | 390,4 × 354,4 contra 385,4 × 349,4 |
| F.8.4.3.a X-brace | 2 diagonais, bitola B |
| F.8.6.3.a/.b prato em curso total | 107,3 mm |
| F.8.6.3.c cilindro mestre | **32,3 mm** (era 10,3) |
| F.8.8.2 desaceleração média | 17,8 g |
| check_rules | **85 aprovações, 0 reprovações** |
| colisões com peça móvel | 0 |
| margem nos casos de serviço | **1,63×** |
| bitolas alteradas | nenhuma |
| rigidez torcional | 2971 → **3135 N·m/grau** |
| massa | 333,6 → **337,6 kg** |
| CG | 298 mm (inalterado) |
| distribuição | 42% → **43% dianteira** |
| tilt IN.11.2 | 62,2° |

## Custo

**+4,0 kg** — placa de aço 1,6, espuma 0,6, fixadores e cola 0,8, tubos das diagonais 1,0. O CG não subiu, e a distribuição foi para 43% dianteira, que ajuda o balanço de rolagem: a barra estabilizadora passou a pedir 166 N·m/grau (14 mm maciça, 304 mm livres).

**Nariz a 864 mm à frente do eixo dianteiro.** Comprimento total 2894 mm para 1590 de entre-eixos. É a soma dos 80 mm da Fase 1 com os 10 desta, mais os 200 mm de atenuador que a regra exige.

## Fica pendente

O relatório IAD (F.8.8.1) faz parte da SES e tem prazo próprio. Se o time for de atenuador padrão, ele é só fotos e nota fiscal; se for custom, precisa do ensaio, que é válido por **um único ano de competição** (F.8.8.5).

As duas diagonais do anteparo se cruzam no centro — é inerente a um X-brace, e entra na mesma conta dos 34 nós cruzados fabricáveis.

---

# Registro da Fase 6 — executada

## O manequim não foi inventado nesta fase

Quadril (0; 173; 450) e encosto de 35° já estavam em `chassis_def` e já eram usados pelo `check_rules` para o gabarito de piloto e os ângulos de cinto. Ombro a 490 mm do quadril ao longo do dorso, capacete a mais 280:

| | |
|---|---|
| quadril | (0; 173; 450) |
| ombro | (0; 574; 731) |
| capacete | (0; 804; 892), costas em Z=1042 |

## Os 35° decidem duas regras de uma vez

35° é mais que 30, então T.2.1.e classifica como **posição reclinada**. Isso muda duas coisas que não são óbvias:

- **T.2.3.1** passa a exigir arnês de **6 ou 7 pontos**. O de 5 não serve.
- **T.2.5.5** muda a faixa do ângulo do cinto subabdominal de 45–65 para **60–80°**.

O arnês aqui é de seis pontos, e o subabdominal já estava em 66,1° — dentro da faixa nova, mas fora da antiga. Tinha sido dimensionado certo por acaso.

## Cintos

| cinto | resultado | regra |
|---|---|---|
| subabdominal | 66,1° | T.2.5.5: 60 a 80 |
| ombro | 2,1° abaixo da horizontal | T.2.6.1: −10 a +20 |
| espaçamento de ombro | 200 mm | T.2.6.2: 175 a 235 |
| anti-submarino | 10° para trás | T.2.7.2.a: máximo 20 |
| espaçamento anti-sub | 100 mm | T.2.7.2.a: cerca de 100 |

O anti-submarino precisou de **travessa própria em Z=440**. A do subabdominal está em Z=500, atrás da virilha (Z=420): ancorar nela puxaria o cinto 33° para trás, contra os 20 do limite.

## Head restraint — foi ele que matou a Opção A da Fase 1

O espaço disponível é o que sobra entre as costas do capacete (Z=1042) e a face dianteira do santo antônio (Z=1107,3): **65,6 mm**.

T.2.8.6.a manda a espuma ficar a no máximo 25 mm do capacete, e T.2.8.7.b pede 38 mm de espuma no mínimo. 25 + 38 = 63, que cabe nos 65,6 com folga de 2,6 mm. Adotei 20 mm de folga + 38 de espuma → **sobram 7,6 mm**.

É esta conta que tornava impossível recuar o banco 77 mm na Fase 1: cada milímetro de quadril come 0,574 mm deste espaço.

Altura de **280 mm** resolve T.2.8.7.d pela segunda opção (altura mínima de 28 cm), sem precisar dos 175 mm de ajuste que a primeira exige. Largura 200 contra os 150 mínimos. Contato do capacete no centro → 140 mm até a borda, contra os 50 de T.2.8.6.b.

Fixação em duas travessas novas do santo antônio, em Y=680 e Y=930, como T.2.8.5 exige (perto do topo **e** perto da base).

## Validação

| verificação | resultado |
|---|---|
| T.2.3.1 arnês de 6 pontos | reclinada → 6 pontos |
| T.2.5.5 ângulo subabdominal | 66,1° |
| T.2.6.1 / T.2.6.2 ombro | 2,1° abaixo, 200 mm de espaçamento |
| T.2.7.2.a anti-submarino | 10° para trás, 100 mm |
| T.2.4.3.b espessura das orelhas | 1,6 mm |
| T.2.8.6.a folga do head restraint | 20 mm (máximo 25) |
| T.2.8.6.b contato à borda | 140 mm (mínimo 50) |
| T.2.8.7 espuma | 38 × 200 × 280 mm, 560 cm² |
| T.2.8.5 fixação | 2 travessas, Y=680 e 930 |
| T.1.5.1.a ponto mais baixo do banco | Y=73,0 contra tubo em 72,7 |
| check_rules | **97 aprovações, 0 reprovações** |
| colisões com peça móvel | 0 |
| margem nos casos de serviço | **1,63×** |
| bitolas alteradas | nenhuma |
| rigidez torcional | 3135 → **3161 N·m/grau** |
| massa | 337,6 → **347,2 kg** |
| CG | 298 → **301 mm** |
| distribuição | 43% → **44% dianteira** |
| tilt IN.11.2 | **61,9°** |

## Custo

**+9,6 kg**: assento 4,0, arnês de 6 pontos com orelhas 2,5, head restraint 1,0, acolchoamento SFI 45.1 do arco 0,5, e 1,6 kg das três travessas novas.

**CG subiu 3 mm, para 301.** Restam **25 mm** até o limite de 326 do tilt test. As fases que faltam — proteções, assoalho, corta-fogo, carenagem — todas somam massa alta.

A barra estabilizadora dianteira passou a pedir 173 N·m/grau: 14 mm maciça, **290 mm** livres.

## Fica pendente

As orelhas de cinto têm de aguentar **15 kN com um cinto e 30 kN com dois**, em arrancamento **e** em rasgamento (T.2.4.3.a). E a fixação do head restraint, 900 N para trás e 300 N lateral (T.2.8.5). Nenhum dos dois é modelo de viga — é FEA sólida da orelha, na mesma lista da FEA das orelhas de suspensão e dos pontos de fixação do pack.

Os cintos passam pelo encosto do banco. T.2.5.3 permite, desde que o furo seja arrebitado ou com ilhós — está declarado como passagem de projeto, não como choque.


---

# Ajuste de ergonomia — volante

Fora do plano de fases, e não é reprovação de regulamento: T.1.4.4 só exige o volante abaixo do topo do arco frontal, e isso sempre esteve cumprido.

## O que estava errado

Distância ombro-volante de **396 mm**. Com braço e antebraço de 330 mm cada, isso é **cotovelo a 74°**. Piloto de fórmula dirige entre 100 e 130.

O piloto não podia recuar para abrir espaço: está preso pelo head restraint, que está preso pelo santo antônio, que está preso pelo motor atravessado — a folga entre o arco e o motor é de **2,3 mm**. Então quem anda é o volante.

## O que foi feito

Centro do volante de Z=340 para **Z=210**.

| | antes | depois |
|---|---|---|
| ombro → volante | 396 mm | **525 mm** |
| cotovelo | 74° | **105°** |
| coluna | 647 mm a 25,4° | **542 mm a 32,9°** |
| folga do aro ao topo do arco | 70 mm | 73 mm |
| folga do aro à coxa | 194 mm | 109 mm |
| ponto mais alto do aro (T.1.4.4) | 638 mm | **629 mm** (arco em 660) |

O aro para **163 mm atrás** do plano do arco frontal — o perfil em D tem topo em Y≈575 e o arco tem 647 úteis, então nunca houve risco de encostar.

Entrou uma checagem nova no `check_rules`, marcada como *não é regra*, para o ângulo de cotovelo. Foi o que pegou o problema.

## Validação

`check_rules` 98 aprovações, 0 reprovações. Gabarito de T.1.2 continua aprovado em todo o trajeto — ele entra atrás do ponto mais traseiro da coluna, que andou junto. Nenhuma colisão nova. Massa, CG e tilt inalterados.

## Uma observação de arquitetura, para a Fase 4

Embaixo do encosto e das costas do piloto, de Z≈500 a 1120 entre o assoalho e o banco, há cerca de **70 litros vazios** — no ponto mais baixo e mais central do carro. É onde a maioria dos FSAE põe o acumulador.

O pack atual está todo atrás, de Z=1470 a 2007, **417 mm atrás do eixo traseiro**. É o que empurra a distribuição para 44/56, o que obriga o pack a ter proteção lateral própria (F.11.2) e o que conflita com o jacking point de VE.2.1.

Mover parte do pack para esse volume ganharia distribuição, baixaria o CG — que hoje tem só 25 mm de margem no tilt test — e resolveria os três de uma vez. Fica registrado para quando a Fase 4 voltar.

---

# Ergonomia do piloto — pescoço, head restraint e faixa de estaturas

Três perguntas do Lucas: o piloto está ergonômico, a cabeça descansa no head restraint, e o carro serve de 1,60 a 1,80 m. As duas primeiras apontaram defeito real.

## 1. A cabeça não descansava

O head restraint tinha sido posicionado por cota de regulamento (T.2.8.6.a, ≤ 25 mm das costas do capacete), não por onde a cabeça de fato para. Invertendo a conta — a cabeça pivota na base do pescoço e encosta onde a espuma estiver:

| espuma em Z | tombo da cabeça |
|---|---|
| 1062 (projeto anterior) | **45°** |
| 1020 | 25° |
| 1000 | 17° |
| 980 | 9° |

A 45° o piloto não encosta: ele segura a cabeça o tempo todo, e o pescoço trabalha a corrida inteira. Era exatamente o que o Lucas suspeitou.

Espuma movida para **Z = 1000**.

## 2. Isso quebrou F.5.6.4.a, e a solução melhorou tudo

Com a cabeça à frente, a folga do capacete ao envelope do arco caiu para 30,4 mm (mínimo 50). Cinco opções comparadas:

| opção | tombo | F.5.6.4.a | cinto lap | cotovelo | topo do capacete |
|---|---|---|---|---|---|
| estado após mover a espuma | 17° | **30 ✗** | 66,1° | 105° | 974 |
| A — arco 1150 → 1190 | 17° | 53 | 66,1° | 105° | 974 |
| **B — encosto 35° → 40°** | **1°** | **54** | 66,1° | **115°** | 948 |
| C — head restraint recuado p/ 1040 | 34° | 66 | 66,1° | 105° | 955 |

Opção B vence em tudo e não custa tubo nenhum: `SEAT_ANGLE = 40.0`. O piloto deita 5° a mais, a cabeça cai naturalmente onde a espuma está, o capacete baixa 26 mm e o cotovelo abre 10°.

Resultado: **tombo de cabeça de 1°** — cabeça praticamente ereta, apoiada, campo de visão sem flexão de pescoço.

O encosto a 40° confirma a Posição Reclinada de T.2.1.e, que já estava tratada: arnês de 6 pontos, cinto subabdominal a 66,1° (faixa reclinada 60–80°).

## 3. Faixa de estaturas: só fecha com pedaleira regulável

Com banco e pedaleira fixos, o quadril de cada piloto para onde a perna alcança:

| estatura | quadril em Z | consequência |
|---|---|---|
| 1,86 m | 445 | referência |
| 1,60 m | 330 | 237 mm de vão até o head restraint, cotovelo 79° |

115 mm de espalhamento. O head restraint só funciona para um piloto, e o pequeno não alcança o volante.

Correção: **quadril fixo em Z = 450 para todo mundo**, e a pedaleira ganha `CURSO_AJUSTE = 120 mm` de ajuste longitudinal. A posição modelada no CAD é a **mais avançada** (piloto maior).

| estatura | prato do pedal em Z | cotovelo |
|---|---|---|
| 1,86 m | −465 (modelado) | 115° |
| 1,80 m | −439 | — |
| 1,70 m | −394 | — |
| 1,60 m | −350 | 128° |

Serve de 1,60 a 1,86 m. O head restraint vale para todos porque a cabeça nunca sai do lugar. V.2.1.1 pede 116 mm de curso de ajuste; temos 120.

## Validação

`check_rules` **100 aprovações, 0 reprovações**. F.5.6.4.a = 53,8 mm · T.2.6.1 = −1,9° · T.2.5.4 = 66,1° · T.2.8.6.a = 0 mm de folga. Massa 347,2 kg · CG 301 mm · tilt 61,9° · torção 3161 N·m/grau. Nenhuma colisão nova.

---

# Registro da Fase 7 — proteções (executada)

## O que entrou

| item | regra | material |
|---|---|---|
| 2 protetores de corrente, anel fechado, 70 mm de largura | T.5.2.7, T.5.2.2 | aço 2,66 mm |
| 2 finger guards, furos de 10 mm | T.5.2.10 | alumínio 1,5 mm |
| caixa do balancim, 5 faces por lado | T.1.3.3 | alumínio 1,5 mm |
| laterais do footbox, 2 triângulos por lado | T.1.3.3 / T.1.7 | alumínio 1,5 mm |
| sanfona da cremalheira (2×) e capa da coluna (2 trechos) | T.1.3.3 | Ø45 e Ø46 |
| fechamento do assoalho, 2 painéis | T.1.7 | alumínio 1,5 mm |
| 2 furos de dreno de 25 mm em Z=1080 | T.5.5.4 | — |
| corta-fogo em Z=1133,5, até Y=680 | T.1.8 | alumínio, aterrado |

Massa total das proteções: **10,4 kg**, centro em Y=219 / Z=622 — abaixo do CG do carro, então o CG **desceu** de 301 para 299 mm.

## Três coisas que a fase obrigou a mexer

**Motor 10 mm para trás (Z 1250 → 1260).** O corta-fogo tem que ficar atrás do ancoradouro do cinto de ombro (Z=1120, senão parte do arnês fica do lado do sistema de tração, T.1.8.1) e à frente do motor. Com o santo antônio de 25,4 mm a face traseira dele está em Z=1132,7 e o motor começava em 1135: sobravam 2,3 mm. Agora sobram 10,8.

**Coroa do diferencial de X=130 para 120 e pack 25 mm mais estreito (x0 140 → 165).** O protetor da corrente 2 tem 70 mm de largura obrigatória e ia parar dentro do caixote do pack. Isso tira volume do pack — a Fase 4 tem que recuperar, e a cavidade de 70 L sob o encosto continua sendo a resposta.

**Folga radial do protetor de 15 para 8 mm.** Com 15 o arco dianteiro do protetor da corrente 2 entrava 4 mm na carcaça do motor. O limite é 11,8 mm: a distância entre o centro do pinhão 13T e o eixo do motor é 159,8 e o raio da carcaça é 115.

## A descoberta que mudou o projeto do abrigo

A ideia inicial era fechar a lateral do footbox inteira e empurrar balancim, push rod e amortecedor para fora do habitáculo. **Não fecha.** Medindo as caixas envolventes: o balancim vai de X=137 a 270 e o push rod de 146 a 497. Os dois entram por dentro de X=175, que é a meia-largura do gabarito de T.1.2 — estão dentro do cockpit. Uma antepara que os separasse do piloto teria que passar por X=131 e cortaria a janela do gabarito em duas.

T.1.3.3 manda **cobrir o componente**, não dividir o cockpit. Então cada balancim ganhou uma caixa em volta do próprio curso (X 131–200, Y 477–608, Z −19–104), aberta só por fora, onde sai o push rod. No plano Z=0 a janela do gabarito ia de 74 a 622; com a caixa sobram 403 mm por baixo dela, contra os 360 exigidos.

## Duas correções que a varredura de folga pegou

Os painéis foram montados **por fora** dos tubos em todo o carro — é isso que mantém T.1.2 de pé, já que no plano Z=−245 a janela tem só 3,6 mm de sobra. Exceção: **a lateral do footbox vai por dentro.** Montada por fora ela batia na barra de direção (−8,0 mm) e nas duas pernas traseiras das bandejas (−7,3 e −6,8). Por dentro não atrapalha o gabarito: no trecho que ele percorre (Z −370 a 220) a face interna nunca chega a |X|=175.

O fundo da caixa do balancim desceu de 494 para 477: o push rod passava a 3,7 mm, e o mínimo adotado é 5.

## Passagens previstas no painel

As duas bandejas, a barra de direção e o push rod **atravessam** a lateral do footbox por definição — os pivôs deles ficam nela. São rasgos com sanfona, não choques. A verificação passou a listá-los separado:

| peça | atravessa em |
|---|---|
| bandeja inferior, perna dianteira | Y 141, Z −116 |
| bandeja inferior, perna traseira | Y 126, Z 91 |
| bandeja superior, perna dianteira | Y 267, Z −135 |
| bandeja superior, perna traseira | Y 197, Z 81 |
| barra de direção | Y 197, Z −227 |
| push rod | Y 206, Z −9 |

Pendência para a Fase 8: medir o **tamanho** de cada rasgo varrendo o curso inteiro. Hoje a verificação reporta só o ponto do pior caso.

## Validação

`check_rules` **121 aprovações, 0 reprovações** (eram 100; entraram 21 checagens de T.5.2.7, T.5.2.2, T.5.2.9, T.5.2.10, T.1.3.3, T.1.2.3.f, T.1.7.2, T.5.5.4 e T.1.8).

Gabarito T.1.2 aprovado em todo o trajeto, agora com os painéis dentro da conta. Interferência sólida: nenhum conflito novo. Varredura de folga: **zero colisões**; sobram os 3 apertados dianteiros e 1 traseiro que já existiam antes da fase.

Torção 3160 N·m/grau. Margem de serviço 1,63× no tubo. Massa **357,6 kg**, CG **299 mm**, tilt **62,1°** (limite de CG 326, margem de 27 mm).

---

# Revisão da suspensão dianteira — três layouts testados, e por que o original ficou

Pedido: encaixar a suspensão no estilo dos F2 modernos, com os amortecedores deitados em cima do bico. Os três desenhos alternativos foram construídos e medidos por inteiro. Todos ficaram piores. Fica o registro para não serem tentados de novo.

## 1. Balancim e amortecedor sobre o braço do arco frontal

Num F2 o "teto" é um deck de carbono largo e plano. Aqui são dois tubos de 25 mm subindo inclinados, com 300 mm de vão. Pendurar o balancim neles exigiu tripé de apoio, dois tirantes, push rod de 585 mm, e o braço do arco virou caminho de carga da suspensão.

Duas amarras geométricas apareceram no caminho e valem ser guardadas:

**O push rod não pode apontar para a linha de centro.** Indo da rótula inferior (X=490) a um balancim em X=130 ele cruza o braço do arco frontal em X=158. Para passar 20 mm por cima, o balancim teria que ficar em Y=711 — 50 mm acima do topo do arco.

**Com o amortecedor deitado em Z, o eixo do balancim fica horizontal.** Não é escolha: o eixo tem que ser perpendicular ao amortecedor e ao push rod ao mesmo tempo, então `n = versor(u_pushrod × u_amortecedor)`. O plano de giro passa a conter Z e uma única direção horizontal, e o braço do amortecedor só anda para dentro se subir junto — 35 mm para dentro custam 49 mm de altura.

Resultado: margem de solda no meio-fio 0,96× → 0,91×, conjunto 190 mm mais alto, cinco membros a mais por lado.

## 2. Balancim na baia lateral com o braço do push rod virado para a frente

Tentativa de tirar a ponta do balancim de dentro de |X|=175 sem subir nada. PRR de X=153 para 215. Nessa inclinação o push rod chega a X=258 já em Y=478 — exatamente onde o amortecedor corre. **Colisão de 38,9 mm** em curso pleno.

## 3. Balancim por fora do amortecedor (PRR em X=285)

Geometricamente é o melhor dos três: um único par apertado em toda a varredura, push rod de 414 mm quase vertical, nada dentro de |X|=175. Mas tira o balancim de junto do arco frontal, que é o anel mais rígido da dianteira, e o apoio vira balanço sobre o footbox.

Duas tentativas de apoio, as duas medidas:

| apoio do mancal | tensão no meio-fio | margem de solda |
|---|---|---|
| pé vertical no suporte do anteparo | 386 MPa | 0,47× |
| duas pernas até a longarina inferior | 354 MPa | 0,51× |

E a rigidez torcional caiu de 3161 para 2973 N·m/grau.

## O que ficou

A posição original. O balancim encostado no arco frontal é o caminho de carga mais curto que existe neste carro, e nenhuma das três alternativas pagou por sair de lá.

O único preço é que o braço do push rod aponta para dentro e a ponta chega a X=137 — dentro dos 175 mm do gabarito, portanto dentro do cockpit para efeito de T.1.3.3. Isso se resolve com a caixa de proteção da Fase 7: **dez chapas de alumínio de 1,5 mm, menos de 1 kg, aparafusadas e removíveis**. Sai mais barato que qualquer item da lista acima.

A caixa cresceu 7 mm para a frente e 6 mm para trás (Z de −26 a 110) porque a checagem passou a medir o trecho real do balancim em vez de uma caixa envolvente digitada à mão.

## Validação do estado restaurado

`check_rules` **124 aprovações, 0 reprovações** — seis a mais que antes, porque a checagem de T.1.3.3 agora emite uma linha por peça móvel e é derivada da geometria de `susp_def`, não de cotas fixas.

Gabarito T.1.2 aprovado. Zero colisões em curso; sobram os 3 apertados dianteiros e 1 traseiro que já existiam. Margem de solda no meio-fio **0,96×**, torção **3160 N·m/grau**, relação de movimento **0,512**, massa 357,2 kg, CG 299 mm, tilt 62,1°.

---

# Registro da Fase 8 — freio, direção e suspensão (executada)

## Barra estabilizadora dianteira

Não é enfeite. Sem ela a transferência lateral fica em 37,3 % na dianteira contra 44 % de peso: o carro sai **sobresterçante de fábrica**. `molas.py` pede 180 N·m/grau a mais na rolagem dianteira.

| | |
|---|---|
| barra | maciça de 14 mm, **279 mm** entre mancais |
| braços | lâmina de 60 mm, em Y=600, Z=80 |
| pega no balancim | raio 75 mm, igual ao braço do amortecedor |
| bieleta | 61 mm |
| rigidez entregue | **180 N·m/grau** |

Os 279 mm corrigem um número velho: os 347 mm da auditoria anterior valiam para a relação de movimento 0,638 do layout que foi descartado. Com a relação restaurada, 0,512, a barra tem que ser **mais curta** — a bieleta anda menos por mm de roda, então a barra precisa torcer mais rígido.

**A posição da pega teve que ser varrida.** A primeira tentativa pôs a pega 30° adiante do braço do push rod, e a bieleta cruzava o próprio push rod em 12,7 mm com a suspensão em curso. Uma varredura de 24 direções contra 10 posições de barra mostrou que a direção **oposta** à do braço do push rod é a única com folga confortável em tudo: 123 mm do push rod, 45 do braço do balancim, 57 do amortecedor, 48 dos apoios. De quebra a pega vai para X=244, fora dos 175 mm do gabarito — a bieleta não está no cockpit e não precisa de abrigo.

**E a barra melhorou a estrutura.** Ligando os dois mancais de balancim por uma barra transversal:

| | antes da Fase 8 | depois |
|---|---|---|
| margem de solda, meio-fio | 0,96× | **1,08×** |
| rigidez torcional | 3160 | **3195 N·m/grau** |

Os dois apoios do mancal precisaram subir de bitola C (25,4 × 1,2) para A (25,4 × 2,4): com a seção fina eles viravam o membro mais carregado do carro, com 228 MPa e margem de 0,79×.

## Freios, BOTS e luz de freio

Dois circuitos independentes com reservatório próprio de 60 ml cada (T.3.1.3/.4), linhas de 4,76 mm em malha de aço (T.3.1.7), ponto mais baixo do sistema em Y=267 contra Y=60 do chassi (T.3.1.9). O BOTS é interruptor mecânico SPST no pedestal da pedaleira, atrás do pedal de freio, abrindo o Shutdown Circuit e não rearmável pelo piloto. A luz de freio é uma tira de 180 × 20 mm = 18 cm² (mínimo 15), LEDs a 18 mm (máximo 20), em Y=520 — entre a linha de roda (260) e o ombro do piloto (548).

## V.3.1.1 confirmado

A regra diz **curso útil de roda**, não de amortecedor: "usable minimum wheel travel of 50 mm, with a driver seated". Temos ±25 mm nos dois eixos, ou seja 50 mm exatos. Cumpre, mas sem folga — qualquer batente mais conservador reprova.

## Validação

`check_rules` **140 aprovações, 0 reprovações** (eram 124; entraram 16 checagens da Fase 8). Gabarito aprovado. Zero colisões em curso — só os 3 apertados dianteiros e 1 traseiro que já existiam. Massa **360,7 kg**, CG **300 mm**, tilt 62,0°.
