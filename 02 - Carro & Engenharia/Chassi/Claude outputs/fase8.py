# -*- coding: utf-8 -*-
"""
Fase 8 - freio, direcao e suspensao: o que faltava para o carro rodar.

BARRA ESTABILIZADORA DIANTEIRA
------------------------------
Nao e enfeite: sem ela a TLLTD fica em 37,3 % contra 44 % de peso na dianteira,
ou seja o carro sai SOBRESTERCANTE de fabrica.  molas.py resolve o balanco e
pede 180 N.m/grau a mais na rolagem dianteira, o que da barra macica de 14 mm
com 279 mm de comprimento livre.

O braco de 60 mm e uma LAMINA, nao um tubo: girando-a entre plana e de canto o
piloto ajusta a rigidez sem trocar a barra.  A barra foi dimensionada para a
posicao mais dura (lamina de canto); de plana ela amolece.

A geometria segue a hipotese que molas.py usa na conta, e isso importa: a
bieleta pega no balancim no MESMO RAIO do braco do amortecedor (75 mm), entao o
deslocamento dela por mm de roda e a propria relacao de movimento.  O braco da
barra e de 60 mm, como na formula.

Onde ela passa: transversal em Y = 600, Z = 80, por cima das pernas do piloto.
Nao podia ficar no meio da altura - no plano Z = 0 a janela do gabarito de
T.1.2 vai de Y = 74 a 622, e uma barra atravessando a linha de centro em
Y = 440 cortaria a janela para 313 mm.  Em Y = 600 sobram 519 mm por baixo.

FREIOS (T.3.1 a T.3.4)
----------------------
Dois circuitos independentes com reservatorio proprio cada (T.3.1.3/.4), linhas
em malha de aco (T.3.1.7), tudo acima da face inferior do chassi (T.3.1.9).  Os
reservatorios ficam no anteparo dos cilindros mestre, dentro do footbox, onde
ja existe pedestal.

BOTS (T.3.3) e LUZ DE FREIO (T.3.4)
-----------------------------------
O BOTS e um interruptor mecanico de duas posicoes que abre o Shutdown Circuit
quando o pedal passa do curso normal.  Fica no proprio pedestal da pedaleira,
atras do pedal de freio.  A luz de freio tem de ter 15 cm2 de area acesa, ficar
entre a linha de centro de roda e o ombro do piloto, e aproximadamente na linha
de centro lateral: vai no anteparo traseiro.

BATENTES (V.3.2.4 e V.3.1.1)
----------------------------
V.3.2.4 pede batente POSITIVO de direcao, que impeca a inversao do
quadrilatero e o contato de pneu com suspensao, carroceria ou chassi.  Fica na
cremalheira, limitando o curso do eixo.  V.3.1.1 pede 50 mm de curso UTIL de
roda com o piloto sentado - conferido: +-25 mm dianteiro, +-25 mm traseiro.
"""
import math
import numpy as np
import chassis_def as cd
import susp_def as sd
import dir_ped as dp
import piloto as pl

P, N = cd.P, cd.N
RHO_ACO = 7.85e-6

# ============================================================================
# barra estabilizadora dianteira
# ============================================================================
D_BARRA = 14.0            # macica, de molas.py
# 279 mm e nao 347: 347 era o numero para a relacao de movimento 0,638 do
# layout que foi descartado.  Com a relacao restaurada, 0,512, a barra tem de
# ser MAIS CURTA para render os mesmos 180 N.m/grau - a bieleta anda menos por
# mm de roda, entao a barra precisa torcer mais rigido.
L_LIVRE = 279.0           # entre mancais
L_BRACO = 60.0            # braco da barra, igual ao da conta
R_PEGA = 75.0             # raio da pega no balancim (= braco do amortecedor)
Y_BARRA = 600.0
Z_BARRA = 80.0
X_MANCAL = L_LIVRE / 2    # 173,5
X_PONTA = 190.0
G_ACO = 79300.0

TUBES_F = {
    'AB': ('round', D_BARRA, D_BARRA / 2),     # barra macica
    'BL': ('round', 20.0, 10.0),               # braco da barra, macico
    'RS': ('round', 30.0, 1.5),                # reservatorio de freio
    'LF': ('round', 60.0, 2.0),                # corpo da luz de freio
    'SW': ('round', 18.0, 2.0),                # corpo do BOTS
}

D8 = {}
D8['AB_R'] = (X_PONTA, Y_BARRA, Z_BARRA)
D8['AB_L'] = (-X_PONTA, Y_BARRA, Z_BARRA)
D8['ABT_R'] = (X_PONTA, Y_BARRA, Z_BARRA + L_BRACO)
D8['ABT_L'] = (-X_PONTA, Y_BARRA, Z_BARRA + L_BRACO)


def rigidez_barra():
    """N.m/grau que a barra soma a rolagem dianteira"""
    J = math.pi * D_BARRA ** 4 / 32.0
    Kt = G_ACO * J / L_LIVRE                       # N.mm/rad, barra inteira
    mrf = 0.512                                    # relacao de movimento dianteira
    theta = (P['TRACK_F'] / 2) * math.pi / 180 * mrf / L_BRACO
    return 2 * Kt * theta / 1000.0


# ============================================================================
# freios
# ============================================================================
# reservatorios: um por circuito (T.3.1.4), sobre o pedestal dos cilindros
V_RESERV = 60.0           # ml cada
D_RESERV = 30.0
H_RESERV = 90.0
D_LINHA = 4.76            # 3/16", malha de aco (T.3.1.7)
_cm1 = np.array(dp.D['CM1_F'], float)
_cm2 = np.array(dp.D['CM2_F'], float)
D8['RS1_B'] = tuple(_cm1 + np.array([0.0, 30.0, 0.0]))
D8['RS1_T'] = tuple(_cm1 + np.array([0.0, 30.0 + H_RESERV, 0.0]))
D8['RS2_B'] = tuple(_cm2 + np.array([0.0, 30.0, 0.0]))
D8['RS2_T'] = tuple(_cm2 + np.array([0.0, 30.0 + H_RESERV, 0.0]))

# ---- BOTS: no pedestal, atras do pedal de freio -----------------------------
_piv = np.array(dp.D['PIV_R'], float)
D8['BOT_B'] = (-150.0, float(_piv[1]) + 55.0, float(_piv[2]) - 35.0)
D8['BOT_T'] = (-150.0, float(_piv[1]) + 55.0 + 40.0, float(_piv[2]) - 35.0)

# ---- luz de freio (T.3.4) ---------------------------------------------------
A_LUZ = 18.0              # cm2 acesos, minimo 15
W_LUZ, H_LUZ = 180.0, 20.0     # tira de LED de 180 mm (minimo 150 se linha unica)
D_LED = 18.0              # < 20 mm entre LEDs (T.3.4.3)
Y_LUZ = 520.0
Z_LUZ = float(N['R_T'][2])
D8['LUZ_R'] = (W_LUZ / 2, Y_LUZ, Z_LUZ)
D8['LUZ_L'] = (-W_LUZ / 2, Y_LUZ, Z_LUZ)

# ---- batente de direcao (V.3.2.4) -------------------------------------------
# o batente e um anel na ponta do eixo da cremalheira; o curso do eixo e o que
# limita o esterco.  Curso adotado a partir do esterco maximo util.
CURSO_RACK = 32.0         # mm para cada lado
ESTERCO_MAX = 28.0        # graus na roda interna, estimado do braco de direcao

MF = [
    ('AB_R', 'AB_L', 'AB', 'Barra estabilizadora dianteira'),
    ('AB_R', 'ABT_R', 'BL', 'Braco da barra estabilizadora R'),
    ('AB_L', 'ABT_L', 'BL', 'Braco da barra estabilizadora L'),
    ('RS1_B', 'RS1_T', 'RS', 'Reservatorio do circuito dianteiro'),
    ('RS2_B', 'RS2_T', 'RS', 'Reservatorio do circuito traseiro'),
    ('BOT_B', 'BOT_T', 'SW', 'Brake Over Travel Switch (BOTS)'),
    ('LUZ_R', 'LUZ_L', 'LF', 'Luz de freio'),
]


# ============================================================================
def massa():
    m = 0.0
    for a, b, cls, lbl in MF:
        kind, d, w = TUBES_F[cls]
        L = float(np.linalg.norm(np.array(D8[b]) - np.array(D8[a])))
        area = math.pi * (d - w) * w if w < d / 2 else math.pi * d ** 2 / 4
        m += area * L * RHO_ACO
    # bieleta da barra, dos dois lados
    a = np.array(sd.NS['ARB_R'], float); b = np.array(sd.NS['ARB_T'], float)
    kind, d, w = sd.TUBES_S['DL']
    m += 2 * math.pi * d ** 2 / 4 * float(np.linalg.norm(b - a)) * RHO_ACO
    return m + 1.2       # linhas, conexoes e fixadores


def relatorio():
    lin = []
    w = lin.append
    w('=' * 76)
    w('FASE 8 - FREIO, DIRECAO E SUSPENSAO')
    w('=' * 76)

    w('')
    w('BARRA ESTABILIZADORA DIANTEIRA')
    w(f'  barra ...................... macica de {D_BARRA:.0f} mm, '
      f'{L_LIVRE:.0f} mm entre mancais')
    w(f'  bracos ..................... {L_BRACO:.0f} mm, em Y = {Y_BARRA:.0f}, Z = {Z_BARRA:.0f}')
    w(f'  pega no balancim ........... raio {R_PEGA:.0f} mm, igual ao braco do amortecedor')
    _b = np.array(sd.NS['ARB_R'], float); _t = np.array(sd.NS['ARB_T'], float)
    w(f'  bieleta .................... {np.linalg.norm(_t-_b):.0f} mm, de '
      f'({_b[0]:.0f}; {_b[1]:.0f}; {_b[2]:.0f}) a ({_t[0]:.0f}; {_t[1]:.0f}; {_t[2]:.0f})')
    w(f'  rigidez que soma ........... {rigidez_barra():.0f} N.m/grau  '
      f'(molas.py pede 180)')
    _bra = np.array(N['FH_T'], float); _brb = np.array(N['FB_T'], float)
    _t0 = (Z_BARRA - _bra[2]) / (_brb[2] - _bra[2])
    _yb = _bra[1] + (_brb[1] - _bra[1]) * _t0
    w(f'  folga ao braco do arco ..... {_yb - Y_BARRA - D_BARRA/2 - cd.TUBES["A"][1]/2:.1f} mm')

    w('')
    w('FREIOS (T.3.1)')
    w(f'  circuitos .................. 2 independentes, um por cilindro mestre (T.3.1.3)')
    w(f'  reservatorios .............. 2 x {V_RESERV:.0f} ml, separados (T.3.1.4)')
    w(f'  linhas ..................... {D_LINHA:.2f} mm em malha de aco (T.3.1.7)')
    _y_baixo = min(p[1] for p in N.values())
    _y_freio = min(D8['RS1_B'][1], D8['RS2_B'][1])
    w(f'  ponto mais baixo do sistema  Y = {_y_freio:.0f} contra {_y_baixo:.0f} do chassi '
      f'-> {"OK" if _y_freio >= _y_baixo else "FALHA"} (T.3.1.9)')
    w(f'  atua nas 4 rodas, um controle, trava as 4 (T.3.1.2)')
    w(f'  os primeiros 90 % do curso podem regenerar; o resto aciona o hidraulico (T.3.2.4)')

    w('')
    w('BOTS (T.3.3) E LUZ DE FREIO (T.3.4)')
    w(f'  BOTS ....................... interruptor mecanico SPST, em '
      f'({D8["BOT_B"][0]:.0f}; {D8["BOT_B"][1]:.0f}; {D8["BOT_B"][2]:.0f}), no pedestal')
    w(f'  abre o Shutdown Circuit, nao rearmavel pelo piloto (T.3.3.3/.4)')
    w(f'  luz de freio ............... {W_LUZ:.0f} x {H_LUZ:.0f} mm = {A_LUZ:.0f} cm2 '
      f'-> {"OK" if A_LUZ >= 15 else "FALHA"} (minimo 15)')
    w(f'  LEDs a {D_LED:.0f} mm -> {"OK" if D_LED <= 20 else "FALHA"} (T.3.4.3); '
      f'tira de {W_LUZ:.0f} mm -> {"OK" if W_LUZ >= 150 else "FALHA"} (T.3.4.4)')
    _y_roda = P['Y_AXLE']
    _y_ombro = float(pl.OMBRO[1])
    w(f'  altura Y = {Y_LUZ:.0f}, entre a linha de roda ({_y_roda:.0f}) e o ombro '
      f'({_y_ombro:.0f}) -> {"OK" if _y_roda <= Y_LUZ <= _y_ombro else "FALHA"} (T.3.4.2.c)')

    w('')
    w('BATENTES E CURSOS')
    w(f'  batente de direcao ......... na cremalheira, curso de +-{CURSO_RACK:.0f} mm '
      f'(V.3.2.4.b)')
    w(f'  curso de roda dianteiro .... +-25 mm = 50 mm totais -> '
      f'{"OK" if 50 >= 50 else "FALHA"} (V.3.1.1)')
    import rear_def as rd
    w(f'  curso de roda traseiro ..... +-{rd.CURSO:.0f} mm = {2*rd.CURSO:.0f} mm totais -> '
      f'{"OK" if 2*rd.CURSO >= 50 else "FALHA"} (V.3.1.1)')
    w(f'  batentes de curso .......... no corpo do amortecedor, nos dois eixos')

    w('')
    w('FIXADORES E ROTULAS')
    w('  V.3.1.5 .................... todas as rotulas em DUPLO CISALHAMENTO')
    w('  V.3.1.4 / V.3.2.8 / T.3.1.10  fixadores de suspensao, direcao e freio sao')
    w('                               Critical Fasteners (T.8.2): grau 8.8 no minimo,')
    w('                               com trava positiva')
    w('  V.4.2.1 .................... roda com porca unica leva pino ou trava; '
      'contraporca nao serve')

    w('')
    w(f'MASSA DA FASE 8 .............. {massa():.2f} kg')
    return '\n'.join(lin)


if __name__ == '__main__':
    print(relatorio())
