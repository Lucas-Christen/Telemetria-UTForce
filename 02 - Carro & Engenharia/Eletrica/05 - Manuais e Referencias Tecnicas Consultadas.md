---
tipo: referencia-tecnica
area: faculdade
projeto: "UTForce E-Racing"
data_atualizacao: 2026-12-03
topico: "Manuais Oficiais e Normas Consultadas — WTE300, CVW300 e Orion BMS"
tags:
  - faculdade/extensao
  - eletrica
  - manuais
  - referencias
  - weg-cvw300
  - weg-wte300
  - orion-bms
---

# 📚 05 — Manuais e Referências Técnicas Consultadas

Lista de todos os manuais oficiais dos fabricantes e normas técnicas utilizados para definir as pinagens, conectores, regras de jumper, cores e procedimentos de segurança desta documentação.

---

## 1. WEG — Inversor CVW300 e Motor de Tração WTE300

| Documento                                                                     | Código / Fonte Oficial                                                                                                                                                | O que foi extraído para a documentação                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| :---------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Manual do Usuário — Inversor de Tração Elétrica CVW300**                    | Doc. WEG **`10001832424`** (v2.0X)<br>[Download PDF (WEG)](https://static.weg.net/medias/downloadcenter/hdf/h8f/WEG-cvw300-manual-do-usuario-10001832424-2.0x-m..pdf) | • Capítulo 3 (Instalação e Conexão): pinagem completa dos conectores **XC9 (Preto)** e **XC10 (Cinza)** de 23 pinos.<br>• Especificação do kit **KCS-300**: alojamento TYCO AMPSEAL `P/N 770680-1`, terminais crimp `P/N 770520-1`, ferramenta `TE 58529-1`, bitola ideal `0,5 mm²` para vedação IP66.<br>• Ligação oficial do **Encoder WTE300** no `XC10` (Vermelho→9, Amarelo→2, Verde→4, Azul→6, Preto→8) e **regra obrigatória de jumpear pinos 3, 5 e 7 ao pino 8 (`DGND`)**.<br>• Ligação do **PTC do motor** nos pinos `21` e `22` do `XC9`, falha **`F078`** e parâmetros **`P0341`** / **`P0351`**.<br>• Leitura de entradas digitais no parâmetro **`P0012`**.<br>• Recomendações de blindagem EMI (chaveamento 10 kHz), separação de cabos e terminação CAN de `120 Ω / 0,25 W`. |
| **Central de Downloads / Catálogo Mobilidade Elétrica WEG (CVW300 + WTE300)** | [WEG — Site Oficial / Central de Downloads](https://www.weg.net)                                                                                                      | • Guia de Instalação Rápida CVW300, Manual da **SoftPLC (WLP)** para parametrização de entradas digitais e telegramas CAN, e folha de dados / curvas do motor de indução veicular **WTE300**.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

> [!note] Verificação obrigatória por número de série
> Antes de energizar o inversor na bancada, confirme no manual exato correspondente à revisão/tensão da sua **CVW300** a faixa de tensão do terminal **`XC10 Pino 17 (UDA)`** (*Key Switch*) e o nível lógico exigido nas entradas digitais (`DI1`/`DI2`).

---

## 2. Orion BMS (Ewert Energy Systems) — Orion BMS Original (24 Células)

| Documento / Recurso | Link Oficial | O que foi extraído para a documentação |
| :--- | :--- | :--- |
| **Orion BMS (Original) — Página do Produto & Documentação** | [orionbms.com/products/orion-bms-original/](https://www.orionbms.com/products/orion-bms-original/) | • Especificações do **Orion BMS Original** (24–180 células, blocos de 12 células por conector *Cell Tap*).<br>• *Wiring & Installation Manual* (conferir a revisão de hardware impressa na etiqueta do BMS, ex. Rev D/E). |
| **Orion BMS — Central Oficial de Downloads (Manuais & Software)** | [orionbms.com/downloads](https://www.orionbms.com/downloads) | • Pinagem oficial do conector **Main I/O** (visão *wire side*): Pino `1` (*Always On*), Pino `2` (*Ready Power*), Pino `7` (*Discharge Enable — low-side/open-drain*), Pino `12` (*Signal GND* obrigatório na rede CAN), **Pino `18` (`CAN1_L`)** e **Pino `19` (`CAN1_H`)**.<br>• Mapeamento do cabo diagnóstico DB9 (CANdapter): `DB9 Pino 3` ↔ `Main I/O Pino 19 (CAN1_H)` e `DB9 Pino 5` ↔ `Main I/O Pino 18 (CAN1_L)`.<br>• Regra oficial para **taps não usados**: nunca deixar flutuando; jumpear ao positivo da última célula ativa do respectivo banco e desmarcar em *Cell Population* no **Orion BMS Utility**.<br>• Regra de segurança: nunca mexer no chicote de *Cell Taps* plugado no BMS; validar com multímetro antes de conectar.<br>• Padrão de cores de fábrica do chicote de *Cell Taps* (Preto para negativo do banco + sequência repetitiva Laranja/Vermelho/Amarelo com numeração impressa nos fios). |
| **Orion BMS — Gerador de Diagramas de Fiação** | [orionbms.com/tools/](https://www.orionbms.com/tools/) | • Ferramenta oficial da Orion para gerar/conferir diagramas específicos por quantidade de células e número de módulos. |

---

## 3. Normas e Convenções Automotivas / EV Aplicadas

| Norma / Padrão | Aplicação nesta Documentação |
| :--- | :--- |
| **ISO 6469 / SAE J1673** | Classificação de Alta Tensão acima de **60 V DC** e obrigatoriedade de capa **Laranja** nos cabos HV. |
| **FSAE Electric Rules** | Requisitos de segurança do *Tractive System*: HVD / MSD removível sem ferramenta, AIR+ e AIR-, circuito de pré-carga/descarga, IMD, BSPD, malha de Shutdown (SDC) em série e monitoramento térmico do acumulador. |
| **SAE J1939** | Convenção automotiva de cores para o barramento CAN: **Amarelo (`CAN_H`)** e **Verde (`CAN_L`)** em par trançado blindado com dois resistores de terminação de `120 Ω`. |
| **IEC 60445 / NBR 5410** | Identificação **Verde/Amarelo** exclusiva para condutores de aterramento e equipotencialização (`PE`). |

---
* 🔗 Índice: [[00 - Documentacao Eletrica e Chicotes (WTE300 + CVW300 + Orion 24c)]]
* 🔗 Voltar para [[⚡ Powertrain, Baterias e Sistema Trativo (Alta Tensao)]]
