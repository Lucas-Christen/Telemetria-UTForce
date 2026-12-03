---
tipo: nota-tecnica
area: faculdade
projeto: "UTForce E-Racing"
data_atualizacao: 2026-12-03
topico: "Cell Taps 2x 10S no Orion BMS Original (24 Células) e Termistores"
tags:
  - faculdade/extensao
  - eletrica
  - baterias
  - bms
  - orion-bms
---

# 🔋 04 — Cell Taps 2x 10S no Orion BMS Original (24 Células)

Documentação da ligação dos **2 módulos de 10S** (`20S 10P` para testes agora → `20S 20P` no carro final) nos 2 bancos de 12 células (**Cell Tap 1** e **Cell Tap 2**) do **Orion BMS Original (versão 24 células)**, incluindo o tratamento obrigatório dos **4 taps não usados** e a configuração de *Cell Population*.

> [!info] Transição de `20S 10P` (testes) para `20S 20P` (carro final)
> A fiação física dos **Cell Taps** e a tabela de **Cell Population** (`1–10` e `13–22` marcados) são **100% idênticas** nas duas versões, pois o número de células em série (`20S`) não muda. Ao passar para `20S 20P`, basta atualizar no *Orion BMS Utility* a **capacidade do pack (Ah)** e os **limites de corrente (DCL/CCL)**.

![[aba_04.png]]

---

## 🧩 Mapeamento Simétrico (10S + 10S)

| Banco do BMS | Módulo Físico | Slots Ativos (`Populated`) | Taps Não Usados (`Unpopulated`) | Regra Física de Jumper |
| :--- | :--- | :---: | :---: | :--- |
| **Cell Tap 1** (13 vias) | **Módulo 1** (`10S 10P`, células 1 a 10) | `Tap 1-` + **Células 1 a 10** | **Taps 11 e 12** | **Jumpear Taps 11 e 12 juntos em `M1_C10+`** |
| **Cell Tap 2** (13 vias) | **Módulo 2** (`10S 10P`, células físicas 11 a 20, pós-HVD) | `Tap 13-` + **Slots 13 a 22** | **Taps 23 e 24** | **Jumpear Taps 23 e 24 juntos em `M2_C20+`** |

> [!info] Sobre as cores dos fios no chicote físico da Orion
> No diagrama acima foram usadas cores distintas em cada linha para facilitar o rastreamento visual. No **chicote original de fábrica da Orion**, o fio negativo de cada banco (`Tap 1-` e `Tap 13-`) é **Preto** e os taps positivos repetem um padrão de fábrica (**Laranja, Vermelho, Amarelo** em grupos + **numeração impressa ao longo de cada fio**). **Sempre confira pela numeração do pino/fio, não só pela cor.**

---

## 💻 Configuração Obrigatória no Software (*Orion BMS Utility*)

Acesse: **`Battery Profile` → `Cell Settings` → `Cell Population Settings`**

- **Células `01` a `10`** (Módulo 1): ✅ **Marcadas (*Populated*)**
- **Células `11` e `12`** (sobra do Tap 1): ❌ **Desmarcadas (*Unpopulated*)**
- **Células `13` a `22`** (Módulo 2 = células físicas 11 a 20): ✅ **Marcadas (*Populated*)**
- **Células `23` e `24`** (sobra do Tap 2): ❌ **Desmarcadas (*Unpopulated*)**

*(Total de células ativas = **20**. Nunca deixe os fios `11, 12, 23, 24` flutuando soltos sem jumper — eles captam ruído e geram leituras falsas/erros internos).*

---

## 🌡️ Termistores NTC do Pack

- **Distribuição sugerida (mínimo):** 2 termistores nos pontos mais quentes do **Módulo 1** + 2 no **Módulo 2** ligados ao conector **Thermistor** do Orion BMS (ou módulo de expansão de termistores caso o regulamento exija monitoramento de ≥ 30% das células).
- Cabo blindado `0,5 mm²` mantido afastado dos barramentos HV.

---

## 🚨 Checklist Obrigatório ANTES de Plugar os Conectores no Orion BMS

> [!danger] Procedimento que evita queimar o BMS na primeira ligação
> 1. **NUNCA** solde, corte ou crimpe fios de Cell Tap com os conectores plugados na carcaça do Orion BMS.
> 2. Com o conector **Cell Tap 1 DESPLUGADO** do BMS, coloque a ponta preta do multímetro no **`Tap 1-`** e meça pino a pino:
>    - `Tap 1` ≈ 3,6 V → `Tap 2` ≈ 7,2 V → ... → `Tap 10` ≈ 36 V (sempre crescente, ~3,6 V por degrau!).
>    - **`Tap 11` e `Tap 12` devem ler exatamente a MESMA tensão do `Tap 10`** (diferença = `0,00 V`).
> 3. Repita o mesmo procedimento no **Cell Tap 2 DESPLUGADO** (ponta preta no **`Tap 13-`**, lado pós-HVD):
>    - `Tap 13` ≈ 3,6 V → ... → `Tap 22` ≈ 36 V.
>    - **`Tap 23` e `Tap 24` devem ler exatamente a MESMA tensão do `Tap 22`** (diferença = `0,00 V`).
> 4. Apenas após confirmar 100% da sequência crescente sem inversão de polaridade, plugue os conectores no Orion BMS.

---
* 🔗 Índice: [[00 - Documentacao Eletrica e Chicotes (WTE300 + CVW300 + Orion 24c)]]
* 🔗 Anterior: [[03 - Sinais, Rede CAN, Encoder WTE300 e PTC (XC9, XC10 e Orion Main IO)]] | Próximo: [[05 - Manuais e Referencias Tecnicas Consultadas]]
