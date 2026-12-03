# -*- coding: utf-8 -*-
"""
T.1.1 - abertura do cockpit.  O outro gabarito, o que desce.

O QUE E O ENSAIO
----------------
Um gabarito hexagonal de 600 mm de comprimento e segurado NA HORIZONTAL e
empurrado PARA BAIXO, entre o arco frontal e o arco principal, ate satisfazer
as DUAS condicoes de T.1.1.2:
  a. ter passado 25 mm abaixo do ponto mais baixo do TOPO do side impact
  b. estar a no maximo 320 mm acima do ponto mais baixo do cockpit
Durante a descida ele pode ser transladado para a frente e para tras
(T.1.1.3), mas nao girado.

O QUE SAI DO CARRO PARA O ENSAIO (T.1.1.4)
------------------------------------------
Volante, coluna de direcao, banco e TODO acolchoamento saem.  O que NAO sai:
o firewall (T.1.1.4.c), a cremalheira e qualquer suporte fixo - o texto diz
que o gabarito pode contornar a coluna, "mas nao suportes fixos".

COTAS DO GABARITO (figura de T.1.1.1, pagina 56)
------------------------------------------------
Hexagono simetrico, com a FRENTE no lado estreito:
    u = 0   (borda dianteira)  largura 400 mm  -> meia largura 200
    u = 500 (vertice largo)    largura 550 mm  -> meia largura 275
    u = 600 (borda traseira)   largura 350 mm  -> meia largura 175
Os 75 mm e 100 mm da figura sao as diferencas de meia largura entre o vertice
largo e cada borda - 275-200 e 275-175.  Confere nos dois sentidos.

COMO SE CALCULA AQUI
--------------------
Para cada plano horizontal Y do trajeto, todo tubo, painel e carcaca que cruza
aquele plano vira um circulo (x, z, r).  O gabarito e um poligono no plano
(x, z) que pode deslizar em Z.  Procura-se, para cada Y, o conjunto de offsets
Z em que nenhum circulo entra no poligono.  Depois se verifica que esses
conjuntos se ENCOSTAM de um plano para o proximo: e isso que garante que
existe um caminho continuo de descida, e nao apenas uma folga isolada em cada
altura.
"""
import numpy as np

import chassis_def as cd
import gabarito as gb

P, N = cd.P, cd.N

# ---- gabarito de T.1.1 ------------------------------------------------------
U_VERT = 500.0
COMP = 600.0
MEIA_F, MEIA_V, MEIA_R = 200.0, 275.0, 175.0

POLI = np.array([(  MEIA_F,   0.0), (  MEIA_V, U_VERT), (  MEIA_R, COMP),
                 ( -MEIA_R, COMP), ( -MEIA_V, U_VERT), ( -MEIA_F,   0.0)])

# ---- o que sai do carro para o ensaio (T.1.1.4.a) --------------------------
REMOVIVEL = ('Coluna de direcao', 'Aro do volante', 'Cubo e engate',
             'Capa da coluna', 'Assento', 'Head restraint', 'Cinto',
             'Acolchoamento', 'Placa central do volante', 'Raio do volante')


def _removivel(lbl):
    return any(k.lower() in lbl.lower() for k in REMOVIVEL)


def segmentos():
    return [s for s in gb.segmentos() if not _removivel(s[3])]


def _circulos(segs, y):
    """(x, z, r, rotulo) de tudo que cruza o plano horizontal Y

    O corte de um tubo INCLINADO por um plano horizontal e uma elipse alongada
    NA DIRECAO DO PROPRIO TUBO - nao um circulo grande.  Tratar como circulo de
    raio r/sen(angulo) engordava o tubo tambem de lado, e uma longarina quase
    horizontal virava um obstaculo de 100 mm de largura.  Por isso aqui o
    segmento e AMOSTRADO: cada amostra dentro de r do plano vira um circulinho
    de raio sqrt(r^2 - dy^2), que e a secao real ali.
    """
    out = []
    for a, b, r, lbl in segs:
        L = float(np.linalg.norm(b - a))
        n = max(int(L / 5.0) + 2, 3)
        dy = b[1] - a[1]
        if abs(dy) > 1e-9:                 # so amostra a parte perto do plano
            t0 = (y - r - a[1]) / dy
            t1 = (y + r - a[1]) / dy
            lo, hi = sorted((t0, t1))
            lo, hi = max(lo, 0.0), min(hi, 1.0)
            if lo > hi:
                continue
            n = max(int((hi - lo) * L / 3.0) + 2, 3)
            ts = np.linspace(lo, hi, n)
        else:
            if abs(a[1] - y) > r:
                continue
            ts = np.linspace(0.0, 1.0, n)
        for t in ts:
            p = a + (b - a) * t
            d = abs(float(p[1]) - y)
            if d > r:
                continue
            rr = float(np.sqrt(max(r * r - d * d, 0.0)))
            out.append((float(p[0]), float(p[2]), rr, lbl))
    return out


def _meia_largura(u):
    """meia largura do gabarito a u mm da borda dianteira"""
    u = np.clip(u, 0.0, COMP)
    return np.where(u <= U_VERT,
                    MEIA_F + (MEIA_V - MEIA_F) * u / U_VERT,
                    MEIA_V + (MEIA_R - MEIA_V) * (u - U_VERT) / (COMP - U_VERT))


def _colide(circ, z0):
    """True se algum circulo entra no gabarito posto com a borda dianteira em z0"""
    for x, z, r, lbl in circ:
        u = z - z0
        if u < -r or u > COMP + r:
            continue
        # teste conservador: compara |x| com a meia largura no u do centro,
        # inflada pelo raio
        if abs(x) <= _meia_largura(np.clip(u, 0.0, COMP)) + r:
            return lbl
    return None


def livres(y, z_lo=None, z_hi=None, passo=5.0):
    """intervalos de offset Z em que o gabarito passa, neste plano Y"""
    segs = SEGS
    circ = _circulos(segs, y)
    z_lo = float(N['FH_B'][2]) - 250.0 if z_lo is None else z_lo
    z_hi = float(N['MH_B'][2]) if z_hi is None else z_hi
    zs = np.arange(z_lo, z_hi + passo, passo)
    ok = [z for z in zs if _colide(circ, z) is None]
    faixas = []
    for z in ok:
        if faixas and abs(z - faixas[-1][1]) <= passo * 1.01:
            faixas[-1][1] = z
        else:
            faixas.append([z, z])
    return faixas, circ


def alvos():
    """Y final exigido pelas duas condicoes de T.1.1.2"""
    r_si = cd.TUBES['B'][1] / 2
    y_si = 350.0 + r_si                      # topo do side impact superior
    y_piso = P['Y_FLOOR']
    return y_si - 25.0, y_piso + 320.0


def varredura(passo_y=15.0, verbose=True):
    ya, yb = alvos()
    y_alvo = min(ya, yb)
    y_top = max(p[1] for p in N.values()) + 20.0
    ys = np.arange(y_alvo, y_top, passo_y)[::-1]
    hist, ant = [], None
    for y in ys:
        fx, circ = livres(float(y))
        if not fx:
            pior = _colide(circ, float(N['FH_B'][2]) + 100.0) or '?'
            hist.append((float(y), None, pior))
            ant = None
            continue
        if ant is not None:
            fx = [f for f in fx if any(f[0] <= a[1] + 30.0 and f[1] >= a[0] - 30.0
                                       for a in ant)]
            if not fx:
                hist.append((float(y), None, 'sem continuidade com o plano de cima'))
                continue
        hist.append((float(y), fx, ''))
        ant = fx
    if verbose:
        for y, fx, msg in hist:
            if fx is None:
                print(f'  Y = {y:7.1f}  BLOQUEADO  {msg}')
            else:
                s = ' | '.join(f'{a:.0f} a {b:.0f}' for a, b in fx)
                print(f'  Y = {y:7.1f}  passa com a borda dianteira em Z = {s}')
    return hist, y_alvo


SEGS = segmentos()


def relatorio():
    lin = []
    w = lin.append
    w('=' * 76)
    w('T.1.1 - ABERTURA DO COCKPIT')
    w('=' * 76)
    ya, yb = alvos()
    w('')
    w(f'  gabarito ................... hexagono de {COMP:.0f} mm, '
      f'{2*MEIA_F:.0f} mm na frente, {2*MEIA_V:.0f} mm no vertice, '
      f'{2*MEIA_R:.0f} mm atras')
    w(f'  T.1.1.2.a .................. descer ate Y = {ya:.1f} '
      f'(25 mm abaixo do topo do side impact)')
    w(f'  T.1.1.2.b .................. descer ate Y = {yb:.1f} '
      f'(320 mm acima do piso do cockpit)')
    w(f'  exigencia que manda ........ Y = {min(ya, yb):.1f}')
    w('')
    hist, y_alvo = varredura(verbose=False)
    ruins = [h for h in hist if h[1] is None]
    w(f'  planos varridos ............ {len(hist)}')
    w(f'  planos bloqueados .......... {len(ruins)}')
    for y, _, msg in ruins[:8]:
        w(f'      Y = {y:.0f}: {msg}')
    if hist and hist[-1][1]:
        fx = hist[-1][1]
        folga = max(b - a for a, b in fx)
        w(f'  no plano final (Y = {hist[-1][0]:.0f}) ... passa, com {folga:.0f} mm de '
          f'liberdade longitudinal')
    w('')
    w(f'  RESULTADO .................. {"APROVADO" if not ruins else "REPROVADO"}')
    return '\n'.join(lin)


if __name__ == '__main__':
    print(relatorio())
    print()
    print('detalhe plano a plano:')
    varredura()
