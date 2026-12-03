---
tipo: nota-tecnica
area: faculdade
projeto: "UTForce E-Racing"
data_atualizacao: 2026-12-03
topico: "Sinais, Rede CAN, Encoder WTE300 e PTC — XC9, XC10 e Orion Main I/O"
tags:
  - faculdade/extensao
  - eletrica
  - can-bus
  - encoder
  - weg-cvw300
  - weg-wte300
  - orion-bms
---

# 🔌 03 — Sinais, Rede CAN, Encoder WTE300 e PTC

Mapeamento completo dos conectores de controle da **WEG CVW300 (`XC9` Preto e `XC10` Cinza)**, **Motor WEG WTE300 (Encoder + PTC)**, **Pedal APPS** e **Orion BMS Original (`Main I/O`)**.

![[aba_03.png]]

---

## 🛠️ Especificação Física dos Conectores da WEG CVW300 (Kit `KCS-300`)

- **Alojamentos fêmea:** TYCO / TE Connectivity **AMPSEAL 23 pinos** (IP66) — `XC9` **Preto** (`P/N: 770680-1`) e `XC10` **Cinza**.
- **Terminais metálicos de crimpagem:** TE `P/N: 770520-1` (alicate recomendado: `TE 58529-1`).
- **Bitola recomendada pela WEG:** **`0,5 mm²`** (garante vedação IP66 correta nos selos de borracha do AMPSEAL).

---

## 1. Conector `XC10` (Cinza — 23 Pinos) — Encoder WTE300, APPS e Entradas Digitais

### Ligação Oficial do Encoder Incremental do Motor WEG WTE300

| Cor Oficial do Cabo (WEG WTE300) | Pino no `XC10` | Sinal | Função |
| :--- | :---: | :--- | :--- |
| **Vermelho** | **Pino 09** | `+15V*` | Alimentação auxiliar protegida (+15 V) do encoder |
| **Amarelo** | **Pino 02** | `A` | Canal A do encoder incremental |
| **Verde** | **Pino 04** | `B` | Canal B do encoder incremental |
| **Azul** | **Pino 06** | `Z` | Canal Z (Referência / Index) |
| **Preto** | **Pino 08** | `DGND` | Terra lógico / Comum do encoder |

> [!danger] JUMPER OBRIGATÓRIO NO CONECTOR `XC10` (Manual WEG)
> Para o encoder do motor **WTE300** funcionar na **CVW300**, os **pinos 3 (`A_`), 5 (`B_`) e 7 (`Z_`) DEVEM ser curto-circuitados/jumpeados ao pino 8 (`DGND`)** do próprio `XC10`.

### Pinagem Completa de Referência do `XC10` (Cinza)

| Pino | Sinal | Uso no Projeto / Descrição (Manual WEG) |
| :---: | :--- | :--- |
| `01` | `+5V_ENC` | Alimentação +5 V (não usado p/ encoder +15 V do WTE300) |
| `02` | `A` | **Encoder WTE300 — Canal A (Amarelo)** |
| `03` | `A_` | **JUMPEAR ao Pino 08 (`DGND`)** |
| `04` | `B` | **Encoder WTE300 — Canal B (Verde)** |
| `05` | `B_` | **JUMPEAR ao Pino 08 (`DGND`)** |
| `06` | `Z` | **Encoder WTE300 — Canal Z (Azul)** |
| `07` | `Z_` | **JUMPEAR ao Pino 08 (`DGND`)** |
| `08` | `DGND` | **Terra Digital / Comum Encoder (Preto) + Jumpers 3, 5, 7** |
| `09` | `+15V*` | **Fonte +15 V protegida (Encoder Vermelho + comum da chave `DI2`)** |
| `10` | `DO2` | Saída Digital 2 |
| `11` | `DO3` | Saída Digital 3 |
| `12` | `AI1` | **Pedal Acelerador — Sinal 1 (APPS Primário)** |
| `13` | `AI2` | **Pedal Acelerador — Sinal 2 (APPS Secundário / Freio regen)** |
| `14` | `REF+` | **Referência Analógica Positiva (Alimentação APPS)** |
| `15` | `REF-` | **Referência Analógica Negativa (GND APPS)** |
| `16` | `CONTACTOR` | Acionamento de contator principal (se usado pela CVW300) |
| `17` | `UDA` | Alimentação da eletrônica / *Key Switch* (confirmar faixa de tensão no manual do modelo exato) |
| `18` | `XCA` | Feedback do contator principal |
| `19` | `DI1` | **Habilitação Geral (*Enable*) — vem do Circuito de Shutdown (Doc 02)** |
| `20` | `DI2` | **Seletor de Sentido (Frente / Ré)** |
| `21–23` | `DO1 (NC/NO/COM)` | Saída a relé interna da CVW300 |

---

## 2. Conector `XC9` (Preto — 23 Pinos) — Rede CAN e PTC do Motor WTE300

| Pino | Sinal | Uso no Projeto / Descrição (Manual WEG) |
| :---: | :--- | :--- |
| `01–04` | `A-HMI / B-HMI / +15V / DGND` | Interface IHM (RS-485) |
| `05–06` | `A / B` | Interface RS-485 para PC / Supervisório |
| **`07`** | **`CANH`** | **Barramento CAN High — Amarelo (0,5 mm² par trançado blindado)** |
| **`08`** | **`CANL`** | **Barramento CAN Low — Verde (0,5 mm² par trançado blindado)** |
| `09` | `+15V*` | +15 V auxiliar protegido |
| `10–15` | `DI3` a `DI8` | Entradas Digitais auxiliares (monitoráveis no parâmetro **`P0012`**) |
| `16–19` | `DO4, DO5, AO1, AO2` | Saídas digitais e analógicas |
| **`20`** | **`DGND`** | **Referência comum CAN — Preto (interligar ao Pino 12 do Orion BMS!)** |
| **`21`** | **`PTC+`** | **Sensor térmico PTC do motor WTE300 (+) — Falha `F078` / Parâmetro `P0341`** |
| **`22`** | **`PTC-`** | **Sensor térmico PTC do motor WTE300 (-)** |
| `23` | `NC` | Não conectado |

> [!info] Protocolo CAN na CVW300
> O manual da WEG informa que o protocolo/telegramas CAN podem ser configurados via **WLP (SoftPLC)** e recomenda confirmar a habilitação do firmware CAN com o suporte WEG conforme a versão do inversor.

---

## 3. Orion BMS Original — Conector `Main I/O` (Pinos Críticos)

*(Referência olhando pelo **lado dos fios — wire side** do conector. Sempre conferir pelo **número do pino**, pois as cores do chicote Main I/O podem variar entre lotes da Orion).*

| Pino Orion | Sinal | Conexão no Carro |
| :---: | :--- | :--- |
| **`01`** | `Always On Power` | `+12V` permanente pós-fusível (2A) — mantém dados/configurações |
| **`02`** | `Ready Power` | `+12V` pós-chave (acorda o BMS em modo de operação) |
| **`07`** | `Discharge Enable` | Saída *low-side* → **Bobina Pino 86 do Relé AMS no Shutdown** ([[02 - Circuito de Shutdown (SDC)|Doc 02]]) |
| **`12`** | `Signal GND` | **`GND` comum GLV + referência CAN (`XC9 Pino 20`)** |
| **`18`** | **`CAN1_L`** | **Barramento `CAN_L` (Verde) → `XC9 Pino 08` + DB9 Pino 5 (CANdapter)** |
| **`19`** | **`CAN1_H`** | **Barramento `CAN_H` (Amarelo) → `XC9 Pino 07` + DB9 Pino 3 (CANdapter)** |

> [!warning] Regras de Ouro da Rede CAN
> 1. **Terra comum obrigatório:** o **Pino 12 (`Signal GND`)** do Orion **deve** estar no mesmo potencial de referência do **`XC9 Pino 20 (DGND)`** para evitar queima dos transceivers CAN.
> 2. **Terminação 120 Ω:** colocar dois resistores de **120 Ω / 0,25 W** nas duas pontas físicas do barramento CAN. Com o carro desligado, medir **~60 Ω** entre `CAN_H` e `CAN_L`.

---
* 🔗 Índice: [[00 - Documentacao Eletrica e Chicotes (WTE300 + CVW300 + Orion 24c)]]
* 🔗 Anterior: [[02 - Circuito de Shutdown (SDC)]] | Próximo: [[04 - Cell Taps 2x 10S no Orion BMS 24 Celulas e Termistores]]
