---
tipo: indice-tecnico
area: faculdade
projeto: "UTForce E-Racing"
data_atualizacao: 2026-12-03
topico: "Documentação Elétrica e Chicotes — WTE300 + CVW300 + Orion BMS 24c"
tags:
  - faculdade/extensao
  - eletrica
  - powertrain
  - alta-tensao
  - shutdown
  - bms
  - orion-bms
  - weg-cvw300
  - weg-wte300
  - fsae
---

# ⚡ Documentação Elétrica & Chicotes — UTForce E-Racing

Documentação completa da fiação, pinagens, cores de cabos e regras de segurança do conjunto trativo para **montagem, diagnóstico de bancada e passagem de bastão** da equipe.

## 📦 Configuração Real do Conjunto

| Subsistema               | Equipamento / Especificação                      | Observação Principal                                                                       |
| :----------------------- | :----------------------------------------------- | :----------------------------------------------------------------------------------------- |
| **Motor de Tração**      | **WEG WTE300**                                   | Encoder incremental + sensor térmico **PTC** integrados                                    |
| **Inversor de Tração**   | **WEG CVW300**                                   | Conectores automotivos **AMPSEAL 23 pinos**: `XC9` (Preto) e `XC10` (Cinza)                |
| **BMS**                  | **Orion BMS (Original)** — versão **24 células** | 2 bancos de 12 células (`Cell Tap 1` e `Cell Tap 2`)                                       |
| **Acumulador (Bateria)** | **20S 10P** (testes agora) → **20S 20P** (carro final), em **2 módulos** | **HVD no meio** (2x `10S`). A fiação HV, os *Cell Taps* e o *Cell Population* do Orion são idênticos nas duas fases! |
| **Segurança**            | **Circuito de Shutdown (SDC)** 12V GLV           | Malha em série: Emergência/BOTS → IMD → Relé Orion → BSPD/Interlocks → AIRs + `DI1` CVW300 |

---

## 🗂️ Navegação das Notas Técnicas

1. [[01 - Alta Tensao (2x Modulos 10S 10P, HVD, AIRs, CVW300 e WTE300)|01 — Alta Tensão (Potência e 2x 10S 10P)]]
2. [[02 - Circuito de Shutdown (SDC)|02 — Circuito de Shutdown (SDC)]]
3. [[03 - Sinais, Rede CAN, Encoder WTE300 e PTC (XC9, XC10 e Orion Main IO)|03 — Sinais, Rede CAN, Encoder WTE300 e PTC]]
4. [[04 - Cell Taps 2x 10S no Orion BMS 24 Celulas e Termistores|04 — Cell Taps 2x 10S no Orion BMS 24 Células]]
5. [[05 - Manuais e Referencias Tecnicas Consultadas|05 — Manuais e Referências Técnicas Consultadas]]

---

## ✏️ Arquivo Editável (draw.io)

O diagrama editável completo (com todas as 5 abas revisadas) está salvo dentro do cofre em:
- `arquivos/esquema_ev_wte300_cvw300_orion.drawio`

Para abrir e editar no Linux (Ubuntu):
```bash
drawio "/home/lucaschristen/Documentos/Celso/01 - Faculdade/07 - Extensão/UTForce E-Racing/02 - Carro & Engenharia/Eletrica/arquivos/esquema_ev_wte300_cvw300_orion.drawio" &
```

![[aba_00.png]]

---

## 🎨 Padrão de Cores e Bitolas (Fábrica/Norma vs Convenção da Equipe)

| Cor do Cabo | Bitola Base | Origem do Padrão | Função no Veículo |
| :--- | :---: | :--- | :--- |
| **Laranja (sólido)** | `35 mm²`* | **Norma EV (ISO 6469 / FSAE)** | Alta Tensão `HV+` e fases `U, V, W` do motor WTE300 |
| **Laranja / Preto** | `35 mm²`* | **Norma EV + Identificação** | Alta Tensão `HV-` (cabo laranja identificado em preto nas pontas) |
| **Laranja / Branco** | `2,5 mm²` | **Norma EV + Convenção** | Ramal de Pré-carga HV (em paralelo com AIR+) |
| **Verde / Amarelo** | `16 mm²` | **Norma (IEC / NBR 5410)** | Terra de proteção / equipotencialização (`PE` carcaça/chassi) |
| **Vermelho / Amarelo / Verde / Azul / Preto** | `0,5 mm²` | **Oficial de Fábrica (WEG)** | Cabo do **Encoder do WTE300** (`+15V`, `A`, `B`, `Z`, `GND`) |
| **Amarelo / Verde** | `0,5 mm²` | **Padrão SAE J1939** | Barramento **CAN** (`CAN_H` Amarelo, `CAN_L` Verde, par trançado blindado) |
| **Roxo (Violeta)** | `1,0 mm²` | **Convenção Equipe EV** | Malha em série do **Circuito de Shutdown (SDC)** |
| **Vermelho** | `0,5–1,5 mm²` | **Convenção Automotiva** | Alimentação Baixa Tensão (`+12V GLV` / `+15V*` aux) |
| **Preto** | `0,5–1,5 mm²` | **Convenção Automotiva** | Terra / Referência de Baixa Tensão (`GND` / `DGND`) |
| **Azul / Branco / Cinza** | `0,5 mm²` | **Convenção Equipe EV** | Sinais analógicos/digitais (`APPS`, `PTC`, `DI2`, Pino 7 Orion) |
| **Preto + Laranja/Vermelho/Amarelo** | `20 AWG (~0,5 mm²)` | **Oficial de Fábrica (Orion)** | Chicote original de **Cell Taps** do Orion BMS (numerado fio a fio) |

> [!note] Observação sobre bitola HV
> \*A bitola de `35 mm²` foi adotada como referência inicial; validar o valor definitivo (ex.: `25`, `35` ou `50 mm²`) conforme a corrente de pico parametrizada na CVW300 e o fusível principal HV.

---

## 🚨 3 Regras Críticas Antes de Ligar na Bancada

> [!danger] Checklist de Segurança Obrigatório
> 1. **Encoder WTE300 no `XC10`:** jumpear fisicamente os pinos **3 (`A_`), 5 (`B_`) e 7 (`Z_`) ao pino 8 (`DGND`)**. Sem isso a CVW300 não lê velocidade.
> 2. **Orion BMS 24c com 2x 10S:** **NUNCA** crimpar ou mexer nos fios de *Cell Tap* com o conector plugado no BMS. Jumpear os taps não usados **11–12 em `M1_C10+`** e **23–24 em `M2_C20+`**, e configurar *Cell Population* (`1–10` e `13–22` marcados; `11–12` e `23–24` desmarcados).
> 3. **Rede CAN (Orion ↔ CVW300):** `CAN1_H` = **Pino 19**, `CAN1_L` = **Pino 18**, e o **Pino 12 (`Signal GND`)** do Orion **DEVE** compartilhar terra comum com o **Pino 20 (`DGND`)** do `XC9` da CVW300.

---
* 🔗 Voltar para [[⚡ Powertrain, Baterias e Sistema Trativo (Alta Tensao)]]
* 🔗 Voltar para [[🏎️ UTForce E-Racing - Visao Geral|Visão Geral da UTForce]]
