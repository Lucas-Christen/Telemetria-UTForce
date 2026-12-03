# -*- coding: utf-8 -*-
"""
Manequim do piloto de 1,80 m, para conferir no CAD o que a conta ja diz.

POR QUE ELE EXISTE, SE JA HA UM MODELO DE PILOTO
------------------------------------------------
piloto.py e o modelo que as REGRAS usam: quadril, ombro, capacete, cintos e
head restraint, reduzidos aos pontos que F.5.6, T.2 e T.1.3 medem.  E o que
decide aprovacao.  Este arquivo e outra coisa: um corpo desenhado, com coxa,
canela, pe, braco e antebraco, para olhar e ver se o piloto CABE - se o joelho
passa por baixo do volante, se o cotovelo bate no side impact, se o pe alcanca
o pedal.  Nao substitui as checagens; mostra o que elas querem dizer.

DE ONDE SAEM AS COTAS
---------------------
Proporcoes antropometricas sobre a estatura, as mesmas ja usadas em
check_rules para varrer a faixa de 1,60 a 1,86 m.  Para 1800 mm:

    cabeca (topo ao quadril) .... 0,4140 x H = 745 mm
    ombro (acima do quadril) .... 0,2634 x H = 474 mm
    pescoco ..................... 0,3333 x H = 600 mm
    perna (quadril ao chao) ..... 0,4382 x H = 789 mm
    braco (ombro a mao) ......... 0,1774 x H = 319 mm

POSTURA
-------
A postura NAO e inventada: sai dos mesmos vinculos que o resto do projeto.

  - quadril no ponto fixo do banco (Z = 450), encosto a 40 graus;
  - cabeca apoiada no head restraint, no angulo que piloto.py calculou;
  - maos no aro do volante, no diametro do perfil em D;
  - pe no prato do pedal, na posicao de ajuste de 1,80 m: a pedaleira corre
    120 mm e para 1,80 m o prato fica em Z = -439;
  - joelho resolvido por cinematica: coxa e canela formam o triangulo entre
    quadril e tornozelo, com o joelho empurrado para fora e para cima, que e
    como se senta num carro de formula.
"""
import math
import numpy as np
import chassis_def as cd
import susp_def as sd
import dir_ped as dp
import piloto as pl

P, N = cd.P, cd.N

ESTATURA = 1800.0

# proporcoes sobre a estatura (as mesmas de check_rules)
_H95 = 1860.0
R = dict(cab=770 / _H95, perna=815 / _H95, omb=490 / _H95,
         braco=330 / _H95, pesc=620 / _H95)

L_CAB = R['cab'] * ESTATURA       # quadril ao centro do capacete
L_OMB = R['omb'] * ESTATURA       # quadril ao ombro
L_PESC = R['pesc'] * ESTATURA     # quadril a base do pescoco
L_PERNA = R['perna'] * ESTATURA   # quadril ao tornozelo, esticado
L_BRACO = R['braco'] * ESTATURA   # ombro a mao, esticado

# reparticao dentro de cada membro
# ATENCAO ao 'braco': o 0,1774 nao e o membro superior inteiro, e CADA
# segmento - braco e antebraco medem isso separadamente.  Tomando-o como o
# conjunto, o manequim saia com o cotovelo esticado a 180 graus e a mao 200 mm
# aquem do volante.
F_COXA = 0.52                     # coxa / perna
L_COXA = L_PERNA * F_COXA
L_CANELA = L_PERNA * (1 - F_COXA)
L_UMERO = L_BRACO
L_ANTEBRACO = L_BRACO

# diametros (capsulas)
D_COXA, D_CANELA, D_PE = 150.0, 110.0, 95.0
D_UMERO, D_ANTEBRACO = 95.0, 80.0
D_TRONCO, D_PESCOCO = 300.0, 110.0
R_CAPACETE = pl.R_CAPACETE

X_QUADRIL = 85.0                  # meia-distancia entre os quadris
X_OMBRO = pl.X_OMBRO              # 100
X_PE = 85.0                       # meia-distancia entre os pes

# ---- ancoras vindas do resto do projeto -------------------------------------
HIP = np.array(pl.HIP, float)
DORSO = np.array(pl._DORSO, float)
OMBRO = HIP + L_OMB * DORSO
PESCOCO = HIP + L_PESC * DORSO
CABECA = np.array(pl.CAB_APOIADA, float)      # onde o head restraint a segura

# Pedal na posicao de 1,80 m.  A pedaleira modelada esta na posicao mais
# AVANCADA (piloto de 1,86 m, prato em Z = -476); o estudo de ergonomia poe
# 1,80 m em Z = -439, ou seja 37 mm dos 120 de ajuste.
#
# Cada pe vai no SEU pedal: o direito no acelerador (X = +95), o esquerdo no
# freio (X = -75).  Nao e simetrico, e e assim no carro.
_RECUO_180 = 37.0
PRATO_R = np.array(dp.D['AC_D'], float) + np.array([0.0, 0.0, _RECUO_180])
PRATO_L = np.array(dp.D['FR_D'], float) + np.array([0.0, 0.0, _RECUO_180])
# o tornozelo fica atras e abaixo do prato: a planta apoia na face, nao a ponta
_OFS_TORN = np.array([0.0, -60.0, 140.0])

VOLANTE = np.array(dp.D['VOL'], float)
R_ARO = 125.0                                  # meia-largura do perfil em D


def _junta(a, b, l1, l2, fora):
    """ponto de joelho/cotovelo: intersecao de duas esferas, empurrada p/ 'fora'"""
    d = b - a
    L = float(np.linalg.norm(d))
    L = min(L, l1 + l2 - 1e-6)
    u = d / np.linalg.norm(d)
    x = (l1 ** 2 - l2 ** 2 + L ** 2) / (2 * L)
    h2 = l1 ** 2 - x ** 2
    h = math.sqrt(max(h2, 0.0))
    f = np.array(fora, float)
    f = f - u * float(f @ u)
    n = f / np.linalg.norm(f)
    return a + u * x + n * h


def postura(lado=1.0):
    """pontos do manequim de um lado (lado = +1 direito, -1 esquerdo)"""
    q = {}
    q['HIP'] = HIP
    q['OMBRO'] = OMBRO
    q['PESCOCO'] = PESCOCO
    q['CABECA'] = CABECA

    quadril = HIP + np.array([lado * X_QUADRIL, 0.0, 0.0])
    prato = PRATO_R if lado > 0 else PRATO_L
    tornozelo = prato + _OFS_TORN
    # joelho para CIMA e para FORA: e a postura de formula, pernas por cima do
    # assoalho e joelhos abertos em volta da coluna de direcao
    # a canela roçava a carcaça da cremalheira com folga de -1,3 mm com o
    # joelho a 0,45 para fora.  Mais vertical (0,20) sobe a canela e abre 24 mm,
    # e e a postura certa mesmo: o gabarito de T.1.2 ja mostra que o piso do
    # espaco das pernas, no plano Z = -245, E o topo da cremalheira.
    joelho = _junta(quadril, tornozelo, L_COXA, L_CANELA, (lado * 0.20, 1.0, 0.0))
    q['QUADRIL'] = quadril
    q['JOELHO'] = joelho
    q['TORNOZELO'] = tornozelo
    q['PE'] = tornozelo + np.array([0.0, -25.0, -70.0])

    ombro = OMBRO + np.array([lado * X_OMBRO, 0.0, 0.0])
    mao = VOLANTE + np.array([lado * R_ARO, 0.0, 0.0])
    # cotovelo para BAIXO e para FORA
    cotovelo = _junta(ombro, mao, L_UMERO, L_ANTEBRACO, (lado * 0.7, -1.0, 0.0))
    q['OMBRO_L'] = ombro
    q['COTOVELO'] = cotovelo
    q['MAO'] = mao
    return q


Q = postura(1.0)
Q_L = postura(-1.0)


def solidos():
    """capsulas do manequim, nos dois lados; tipo 'cil_u' = barra macica"""
    out = []
    membros = [
        ('QUADRIL', 'JOELHO', D_COXA, 'Piloto - coxa'),
        ('JOELHO', 'TORNOZELO', D_CANELA, 'Piloto - canela'),
        ('TORNOZELO', 'PE', D_PE, 'Piloto - pe'),
        ('OMBRO_L', 'COTOVELO', D_UMERO, 'Piloto - braco'),
        ('COTOVELO', 'MAO', D_ANTEBRACO, 'Piloto - antebraco'),
    ]
    for lado, qq in ((1.0, Q), (-1.0, Q_L)):
        sf = 'R' if lado > 0 else 'L'
        for a, b, d, lbl in membros:
            out.append(('cil_u', tuple(qq[a]), tuple(qq[b]), d / 2, f'{lbl} {sf}'))
    # tronco, pescoco e capacete: no plano de simetria
    out.append(('cil_u', tuple(HIP), tuple(PESCOCO), D_TRONCO / 2, 'Piloto - tronco'))
    out.append(('cil_u', tuple(PESCOCO), tuple(CABECA - np.array([0., 0., R_CAPACETE * 0.4])),
                D_PESCOCO / 2, 'Piloto - pescoco'))
    out.append(('esfera', tuple(CABECA), R_CAPACETE, 'Piloto - capacete'))
    return out


SOLIDOS_M = solidos()


# ---- folgas que interessam olhar --------------------------------------------
def folgas():
    """[(o que, folga em mm, contra o que)]"""
    def d_seg(p1, q1, p2, q2):
        u, w = q1 - p1, q2 - p2
        a, b, c = u @ u, u @ w, w @ w
        dd, e = u @ (p1 - p2), w @ (p1 - p2)
        den = a * c - b * b
        s = 0.0 if den < 1e-12 else float(np.clip((b * e - c * dd) / den, 0, 1))
        t = float(np.clip((b * s + e) / c, 0, 1)) if c > 1e-12 else 0.0
        s = float(np.clip((b * t - dd) / a, 0, 1)) if a > 1e-12 else 0.0
        return float(np.linalg.norm((p1 + u * s) - (p2 + w * t)))

    out = []
    # joelho contra a coluna de direcao
    col_a = np.array(dp.D['PIN'], float); col_b = np.array(dp.D['VOL'], float)
    d = d_seg(Q['QUADRIL'], Q['JOELHO'], col_a, col_b) - D_COXA / 2 - 23.0
    out.append(('coxa x coluna de direcao', d, 'capa da coluna, raio 23'))
    # joelho contra o aro do volante
    d = float(np.linalg.norm(Q['JOELHO'] - VOLANTE)) - D_CANELA / 2 - R_ARO
    out.append(('joelho x aro do volante', d, 'aro, raio 125'))
    # cotovelo contra o side impact superior
    si_a = np.array(N['SI_T'], float) if 'SI_T' in N else None
    if si_a is not None:
        si_b = np.array(N['MH_SIM'], float)
        d = d_seg(Q['OMBRO_L'], Q['COTOVELO'], si_a, si_b) - D_UMERO / 2 - 12.7
        out.append(('braco x side impact superior', d, 'tubo de 25,4'))
    # capacete contra o santo antonio
    mh = np.array(N['MH_B'], float)
    d = abs(CABECA[2] - P['Z_MH']) - R_CAPACETE - 12.7
    out.append(('capacete x plano do santo antonio', d, 'folga longitudinal'))
    # coxa contra o braco do arco frontal
    bra_a = np.array(N['FH_T'], float); bra_b = np.array(N['FB_T'], float)
    d = d_seg(Q['QUADRIL'], Q['JOELHO'], bra_a, bra_b) - D_COXA / 2 - 12.7
    out.append(('coxa x braco do arco frontal', d, 'tubo de 25,4'))
    # canela contra a cremalheira
    rk = np.array([0.0, dp.Y_RACK, dp.Z_RACK])
    d = d_seg(Q['JOELHO'], Q['TORNOZELO'],
              rk + np.array([dp.X_RACK_S, 0, 0]), rk - np.array([dp.X_RACK_S, 0, 0]))
    d -= D_CANELA / 2 + dp.D_RACK_H / 2
    out.append(('canela x cremalheira', d, 'carcaca de 45'))
    return out


def relatorio():
    lin = []
    w = lin.append
    w('=' * 74)
    w(f'MANEQUIM DO PILOTO - {ESTATURA/10:.0f} cm')
    w('=' * 74)
    w('')
    w('SEGMENTOS')
    w(f'  quadril ao capacete ........ {L_CAB:.0f} mm')
    w(f'  quadril ao ombro ........... {L_OMB:.0f} mm')
    w(f'  coxa ....................... {L_COXA:.0f} mm')
    w(f'  canela ..................... {L_CANELA:.0f} mm')
    w(f'  braco ...................... {L_UMERO:.0f} mm')
    w(f'  antebraco .................. {L_ANTEBRACO:.0f} mm')
    w('')
    w('POSTURA (lado direito)')
    for k in ('HIP', 'QUADRIL', 'JOELHO', 'TORNOZELO', 'PE',
              'OMBRO_L', 'COTOVELO', 'MAO', 'PESCOCO', 'CABECA'):
        p = Q[k]
        w(f'  {k:10s} ({p[0]:7.1f}; {p[1]:7.1f}; {p[2]:7.1f})')
    _c = Q['OMBRO_L'] - Q['COTOVELO']; _a = Q['MAO'] - Q['COTOVELO']
    ang = math.degrees(math.acos(float(_c @ _a) / np.linalg.norm(_c) / np.linalg.norm(_a)))
    _f = Q['QUADRIL'] - Q['JOELHO']; _g = Q['TORNOZELO'] - Q['JOELHO']
    angj = math.degrees(math.acos(float(_f @ _g) / np.linalg.norm(_f) / np.linalg.norm(_g)))
    w('')
    w(f'  cotovelo ................... {ang:.0f} graus')
    w(f'  joelho ..................... {angj:.0f} graus')
    w(f'  pedal recuado .............. {_RECUO_180:.0f} mm dos {dp.CURSO_AJUSTE:.0f} de ajuste')
    w('')
    w('FOLGAS')
    for o_que, d, contra in folgas():
        w(f'  {o_que:34s} {d:+7.1f} mm   ({contra})')
    w('')
    w('  O manequim NAO entra na verificacao de interferencia nem na tabela de')
    w('  massas: a massa do piloto ja esta em massas.py, e as regras sao medidas')
    w('  no modelo de piloto.py, nao neste.')
    return '\n'.join(lin)


if __name__ == '__main__':
    print(relatorio())
