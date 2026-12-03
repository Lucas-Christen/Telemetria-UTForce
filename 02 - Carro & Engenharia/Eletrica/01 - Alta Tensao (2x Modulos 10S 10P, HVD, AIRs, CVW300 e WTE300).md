---
tipo: nota-tecnica
area: faculdade
projeto: "UTForce E-Racing"
data_atualizacao: 2026-12-03
topico: "Alta Tensão — Pack 2x 10S 10P, HVD, AIRs, CVW300 e WTE300"
tags:
  - faculdade/extensao
  - eletrica
  - alta-tensao
  - powertrain
  - weg-cvw300
  - weg-wte300
---

# ⚡ 01 — Sistema de Alta Tensão (2x Módulos 10S 10P)

Diagrama e especificação do caminho de potência de Alta Tensão (*Tractive System — TS*): **Módulo 1 (10S 10P) → HVD → Módulo 2 (10S 10P) → Fusível HV → AIR+ / Pré-carga / AIR- / Sensor Hall → Inversor WEG CVW300 → Motor WEG WTE300**.

![[aba_01.png]]

---

## 🔋 Arquitetura do Pack 20S (Testes `20S 10P` → Carro Final `20S 20P`)

- **Fase atual (bancada / testes):** `20S 10P` dividida em **2 módulos de `10S 10P`**.
- **Configuração final do carro (competição):** `20S 20P` dividida em **2 módulos de `10S 20P`** (~34 kg, conforme [[09 - Massa, CG e tilt]]).
- **Por que o esquema elétrico é o mesmo nas duas fases:** como o número de grupos em série permanece **`20S`** (2x `10S`), a faixa de tensão, o posicionamento do HVD, os AIRs e a ligação no Orion BMS não mudam — apenas dobra a capacidade (Ah) e a corrente disponível em paralelo (ajustar capacidade nominal e limites de corrente no perfil do *Orion BMS Utility* ao migrar para `20S 20P`).
- **Faixa de tensão total (conectado):**
  - Se células **Li-Ion NMC/NCA** (3,6–3,7 V nom / 4,2 V máx): **72–74 V nominal / 84,0 V máximo**.
  - Se células **LiFePO4** (3,2 V nom / 3,65 V máx): **64 V nominal / 73,0 V máximo**.
  - Em ambos os casos, excede **60 V DC**, sendo classificado como **Alta Tensão** (exigindo cabos laranja, HVD, AIRs, IMD, pré-carga e EPIs classe 0).
- **Vantagem do HVD (Maintenance Plug) entre Módulo 1 e Módulo 2:**
  - Quando o HVD é removido, a tensão máxima de cada módulo cai pela metade (**~36–42 V DC**), ficando abaixo do limiar de 60 V DC para manutenção segura.
  - Além disso, o corte cai exatamente entre o **Banco 1 (`Cell Tap 1`)** e o **Banco 2 (`Cell Tap 2`)** do Orion BMS, seguindo a recomendação oficial do fabricante.

---

## 🔌 Fluxo de Potência e Componentes

| Trecho | Conexão | Cor / Bitola | Notas de Montagem |
| :--- | :--- | :--- | :--- |
| **Intermódulo 1** | `Módulo 1 (+)` → `HVD (IN)` | Laranja / `35 mm²` | Cabo flexível HV silicone/XLPE |
| **Intermódulo 2** | `HVD (OUT)` → `Módulo 2 (-)` | Laranja / `35 mm²` | HVD removível sem ferramenta |
| **HV+ Entrada** | `Módulo 2 (+)` → `Fusível HV` → `AIR+ (A1)` | Laranja / `35 mm²` | Fusível dimensionado abaixo da capacidade do cabo |
| **Ramal Pré-carga** | `Pós-Fusível HV` → `Relé + Resistor Pré-carga` → `Pós-AIR+` | Laranja/Branco / `2,5 mm²` | Protegido por fusível dedicado; carrega capacitores da CVW300 |
| **HV+ Saída** | `Pós-AIR+` → `CVW300 (DC+)` | Laranja blindado / `35 mm²` | Malha aterrada conforme manual WEG |
| **HV- Retorno** | `Módulo 1 (-)` → `AIR-` → `Sensor Hall` → `CVW300 (DC-)` | Laranja/Preto blindado / `35 mm²` | Sensor Hall do Orion é passante (respeitar seta de corrente) |
| **Fases Motor** | `CVW300 (U, V, W)` → `WTE300 (U, V, W)` | Laranja (+ ident. fases) blindado / `35 mm²` | Manter o mais curto possível e **longe** do encoder/CAN |
| **Equipotencialização** | `CVW300 (PE)` → `WTE300 (Carcaça PE)` | Verde/Amarelo / `16 mm²` | Ligado à massa do chassi |

---

## 🔄 Sequência de Energização (Pré-carga)

1. Malha de Shutdown ([[02 - Circuito de Shutdown (SDC)|Doc 02]]) 100% fechada → fecha **`AIR-`**.
2. Fecha o **Relé de Pré-carga** → corrente limitada pelo resistor carrega os capacitores do barramento DC da **CVW300** sem soldar os contatos dos contatores.
3. Quando o barramento DC atinge **~95% da tensão do pack**, fecha **`AIR+`** e abre o **Relé de Pré-carga**.

> [!warning] Cuidados de EMI (Manual WEG CVW300)
> O chaveamento PWM do inversor (10 kHz) gera ruído eletromagnético elevado. **Nunca** passe os cabos `DC+`, `DC-`, `U`, `V`, `W` no mesmo conduíte dos cabos do **encoder**, **PTC** ou **rede CAN**.

---
* 🔗 Índice: [[00 - Documentacao Eletrica e Chicotes (WTE300 + CVW300 + Orion 24c)]]
* 🔗 Próximo: [[02 - Circuito de Shutdown (SDC)]]
