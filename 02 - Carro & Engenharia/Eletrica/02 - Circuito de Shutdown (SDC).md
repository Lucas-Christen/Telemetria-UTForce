---
tipo: nota-tecnica
area: faculdade
projeto: "UTForce E-Racing"
data_atualizacao: 2026-12-03
topico: "Circuito de Shutdown (SDC) — Malha de Segurança 12V"
tags:
  - faculdade/extensao
  - eletrica
  - shutdown
  - seguranca
  - orion-bms
  - weg-cvw300
---

# 🛡️ 02 — Circuito de Shutdown (SDC)

Malha de segurança em **série** alimentada em **12V GLV**. Em operação normal, todos os contatos permanecem fechados levando `+12V` às bobinas dos contatores (`AIR+` e `AIR-`) e ao sinal de habilitação da **CVW300**. Se **qualquer** botão de emergência, interlock ou relé de falha abrir, a alta tensão é cortada instantaneamente.

![[aba_02.png]]

---

## 🔗 Ordem dos Blocos na Malha em Série

| Ordem | Bloco | Tipo de Contato | Condição de Abertura |
| :---: | :--- | :--- | :--- |
| **1** | **GLV 12V + Fusível SDC (5A)** | Alimentação origem | Curto-circuito / corte geral GLV |
| **2** | **Chaves de Emergência + BOTS + Inércia** | Contatos **NF** em série | Botão cockpit, lateral esq./dir., BOTS ou impacto |
| **3** | **Relé IMD (Isolação)** | Contato **NA** (fechado c/ IMD OK, com *latch*) | Fuga de isolação HV-Chassi abaixo do limite |
| **4** | **Relé AMS (Orion BMS Original)** | Contato **NA** (30 → 87), bobina 85=`+12V`, 86=`Pino 7 Orion` | Sobretensão, subtensão, sobretemperatura ou erro de célula/corrente no Orion |
| **5** | **Relé BSPD + Interlocks** | Contato **NA** / chaves NF em série | Acelerador+freio simultâneos, abertura do HVD, tampa do acumulador ou conector HV |
| **6** | **Saída Final SDC** | Alimenta **Bobinas `AIR+` / `AIR-`** + **`XC10 Pino 19 (DI1)`** da CVW300 | Desenergiza AIRs e bloqueia o inversor imediatamente |

---

## ⚙️ Integração do Orion BMS (Pino 7) e da WEG CVW300 (`DI1`)

- **Orion BMS — Pino 7 (`Discharge Enable`):**
  - É uma saída **low-side (open-drain)**: quando o pack 20S está saudável, o Orion puxa o Pino 7 para `GND`, energizando a bobina do Relé AMS (pino `86` vai para ~0V) e fechando o contato `30–87` no SDC.
  - Em caso de falha, o Orion abre o Pino 7 (flutua), a bobina desarma e o SDC abre.
- **WEG CVW300 — Conector `XC10` Pino 19 (`DI1`):**
  - Derivação em cabo `0,5 mm²` (padrão vedação AMPSEAL IP66) para a entrada digital configurada como **Habilitação Geral (*Enable*)**.
  - **Atenção:** confirmar no manual da versão exata da CVW300 o nível de tensão aceito em `DI1` (12V vs 15V) e a ligação do **Pino 17 (`UDA` — Key Switch)**.

---

## 🔧 Guia Rápido de Diagnóstico (Multímetro em 2 Minutos)

> [!tip] Como achar onde o Shutdown abriu
> 1. Coloque o multímetro em tensão DC (`20V`) com a **ponta preta fixa no `GND GLV`**.
> 2. Meça **+12V** ponto a ponto da esquerda para a direita:
>    - Pós-fusível GLV → Saída Chaves de Emergência → Pino 87 Relé IMD → Pino 87 Relé Orion BMS → Pino 87 Relé BSPD → Positivo das bobinas dos AIRs.
> 3. Onde a tensão cair para **0V**, a falha está no componente imediatamente anterior.
> 4. **Se parou no Relé Orion BMS:** meça o **Pino 86** do relé. Se estiver em `~12V` (em vez de `~0V`), o Orion BMS está com alguma falha ativa — conecte o **CANdapter + Orion BMS Utility** para ler o código de erro.

---
* 🔗 Índice: [[00 - Documentacao Eletrica e Chicotes (WTE300 + CVW300 + Orion 24c)]]
* 🔗 Anterior: [[01 - Alta Tensao (2x Modulos 10S 10P, HVD, AIRs, CVW300 e WTE300)]] | Próximo: [[03 - Sinais, Rede CAN, Encoder WTE300 e PTC (XC9, XC10 e Orion Main IO)]]
