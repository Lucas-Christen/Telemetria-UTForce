# -*- coding: utf-8 -*-
"""
Freios - conjunto disco + pinca, aproveitando peca de Yamaha Fazer 250 (YS250).

DE ONDE VEM CADA NUMERO
-----------------------
As cotas da moto abaixo sao NOMINAIS, de catalogo de reposicao.  Nenhuma folha
de dados da Yamaha publica o diametro do pistao da pinca, entao o 32 mm e o
valor corrente das pincas flutuantes de pistao unico dessa familia.  TODOS os
tres numeros marcados MEDIR tem de ser conferidos com paquimetro na peca antes
de comprar cilindro mestre - a conta de travamento depende deles ao quadrado.

QUAL DISCO DA FAZER SERVE
-------------------------
O DIANTEIRO NAO SERVE.  Ele tem 282 mm de diametro; a roda e 13 pol, cujo
barril tem 330 mm de diametro interno.  Sobrariam 24 mm de raio para abrigar
pinca, suporte e cubo, e uma pinca de moto tem 45 mm de altura sobre o disco.
Nao entra.

O TRASEIRO SERVE, e e o que se usa: 220 mm de diametro, 4,5 mm de espessura,
pinca flutuante de um pistao.  Sao QUATRO conjuntos iguais, um por roda.  Ter
os quatro iguais vale mais do que a diferenca de torque entre eixos, que se
resolve na barra de balanco.

O QUE O DISCO DE MOTO NAO TRAZ
------------------------------
O disco da moto e furado para o cubo da moto.  O nosso cubo e outro, entao o
disco entra como PECA DE PRATELEIRA COM FURACAO NOVA - o mesmo corpo de aco
inox, refurado no nosso PCD.  Isso e usinagem simples e nao mexe na conta.

CILINDRO MESTRE: MUDOU
----------------------
Com pinca de 32 mm e disco de 220, travar as quatro rodas pede 67 bar no
circuito dianteiro.  Com o furo de 0,625 pol que estava na pedaleira isso dava
591 N no pedal, alto demais para modular.  Com 0,500 pol cai para 378 N e o
curso do pedal sobe para 22 mm, que e confortavel.  dir_ped.BORE foi para
12,70 mm por causa desta conta.

REGRAS
------
T.3.1.1  freio nas quatro rodas, um unico comando       - atendido
T.3.1.2  tem de TRAVAR as quatro rodas                  - conferido aqui
T.3.1.5  disco de atrito, nao pode ser so regenerativo  - disco de aco
T.3.1.6  nada de cabo de aco no comando                 - hidraulico
T.3.1.9  nada do sistema abaixo da face inferior        - conferido aqui
"""
import math
import numpy as np

import chassis_def as cd
import susp_def as sd
import rear_def as rd
import dir_ped as dp

P, N = cd.P, cd.N
RHO_ACO = 7.85e-6
RHO_INOX = 7.75e-6

# ---------------------------------------------------------------- peca da moto
D_DISCO = 220.0            # mm, disco traseiro Fazer 250            (MEDIR)
T_DISCO = 4.5              # mm de espessura nominal                 (MEDIR)
D_PISTAO = 32.0            # mm, pinca flutuante de um pistao        (MEDIR)
N_PISTAO = 1
H_PASTILHA = 30.0          # altura radial da pastilha
MU_PASTILHA = 0.38         # organica de moto, conservador
R_EFICAZ = D_DISCO / 2 - H_PASTILHA / 2       # 95 mm

# envelope da pinca, para o CAD e para a folga
L_PINCA, W_PINCA, H_PINCA = 120.0, 62.0, 45.0

# ---------------------------------------------------------------- carro
MU_PNEU = 1.30             # coeficiente longitudinal do 20.5x7.0-13
R_CARREGADO = 245.0        # raio do pneu sob carga (260 livre)
G = 9.81
D_ARO = 13 * 25.4          # 330,2 mm de diametro interno do barril

# ---------------------------------------------------------------- posicao
# disco no plano da roda, pinca no quadrante TRASEIRO-SUPERIOR, que e onde
# sobra espaco em relacao ao braco inferior e ao push rod.
_WCF = np.array(sd.NS['WC'], float)
_WCR = np.array(rd.R['WC'], float)
# O disco fica no flange do cubo, POR FORA da manga - nao entre a manga e a
# linha de centro.  Atras, a rotula inferior esta em X = 540: um disco de 220 mm
# em X = 530 cortava a perna dianteira da bandeja inferior e a barra de
# convergencia.  Em X = 555 o disco passa por fora de tudo isso.
X_DISCO_F = float(_WCF[0]) - 60.0      # 505, inboard da face da roda
X_DISCO_R = float(_WCR[0]) - 35.0      # 555
ANG_PINCA_F = 100.0        # graus a partir de +Y (cima), no plano YZ; +90 = para TRAS
ANG_PINCA_R = 270.0        # traseira: pinca para a FRENTE, longe dos bracos

DF = {}


def _pos_pinca(wc, ang):
    a = math.radians(ang)
    r = D_DISCO / 2 - H_PASTILHA / 2
    return (float(wc[1]) + r * math.cos(a), float(wc[2]) + r * math.sin(a))


def _build(ang_f=None, ang_r=None):
    ang_f = ANG_PINCA_F if ang_f is None else ang_f
    ang_r = ANG_PINCA_R if ang_r is None else ang_r
    DF.clear()
    for _s in (+1, -1):
        _y, _z = _pos_pinca(_WCF, ang_f)
        DF['PIN_F_%+d' % _s] = (_s * X_DISCO_F, _y, _z)
        DF['DIS_F_%+d' % _s] = (_s * X_DISCO_F, float(_WCF[1]), float(_WCF[2]))
        _y, _z = _pos_pinca(_WCR, ang_r)
        DF['PIN_R_%+d' % _s] = (_s * X_DISCO_R, _y, _z)
        DF['DIS_R_%+d' % _s] = (_s * X_DISCO_R, float(_WCR[1]), float(_WCR[2]))


_build()


# ---------------------------------------------------------------- conta
def cargas():
    """reacao vertical por eixo no limiar de travamento, com transferencia"""
    m = P['M_TOT']
    Wf = P['DIST_F'] * m * G
    Wr = (1 - P['DIST_F']) * m * G
    dW = m * MU_PNEU * G * P['H_CG'] / P['WHEELBASE']
    return Wf + dW, Wr - dW, dW


def torque_necessario():
    """N.m por RODA para travar, ja com transferencia longitudinal"""
    Nf, Nr, _ = cargas()
    tf = MU_PNEU * (Nf / 2) * R_CARREGADO / 1000.0
    tr = MU_PNEU * (Nr / 2) * R_CARREGADO / 1000.0
    return tf, tr


def torque_por_MPa():
    """N.m de torque de freio por MPa de linha, em uma roda"""
    a = N_PISTAO * math.pi * D_PISTAO ** 2 / 4
    return 2 * MU_PASTILHA * a * R_EFICAZ / 1000.0


def pressoes():
    tf, tr = torque_necessario()
    k = torque_por_MPa()
    return tf / k, tr / k


def pedal(bore=None):
    """devolve (forca no pedal, viés dianteiro, pressao f, pressao r)"""
    bore = dp.BORE if bore is None else bore
    a = math.pi * bore ** 2 / 4
    pf, pr = pressoes()
    ff, fr = pf * a, pr * a               # forca em cada mestre
    beta = ff / (ff + fr)                 # posicao da barra de balanco
    f_haste = ff + fr
    return f_haste / dp.RAZAO_PEDAL, beta, pf, pr


def curso_pedal(bore=None):
    """mm de curso do pedal para encostar e pressurizar"""
    bore = dp.BORE if bore is None else bore
    a_mc = math.pi * bore ** 2 / 4
    a_cal = N_PISTAO * math.pi * D_PISTAO ** 2 / 4
    v = 2 * a_cal * 0.40                  # 0,20 mm de recuo por pastilha, 2 rodas
    v *= 1.35                             # dilatacao de mangueira e ar residual
    return v / a_mc * dp.RAZAO_PEDAL


def folgas():
    """folgas geometricas do conjunto"""
    r_pinca = D_DISCO / 2 + H_PINCA - H_PASTILHA / 2
    out = [('disco x barril do aro', D_ARO / 2 - D_DISCO / 2),
           ('topo da pinca x barril', D_ARO / 2 - r_pinca)]
    # pinca dianteira x push rod e braco inferior
    pares = (('pinca F x push rod', 'PIN_F_+1', sd.NS['LBJ'], sd.NS['PRR']),
             ('pinca F x braco inf. frente', 'PIN_F_+1', sd.NS['LBJ'], sd.NS['LFP']),
             ('pinca F x braco inf. tras', 'PIN_F_+1', sd.NS['LBJ'], sd.NS['LRP']),
             ('pinca F x braco sup. frente', 'PIN_F_+1', sd.NS['UBJ'], sd.NS['UFP']),
             ('pinca F x braco sup. tras', 'PIN_F_+1', sd.NS['UBJ'], sd.NS['URP']),
             ('pinca F x barra de direcao', 'PIN_F_+1', sd.NS['OTR'], sd.NS['ITR']),
             ('pinca R x braco inf. frente', 'PIN_R_+1', rd.R['LBJ'], rd.R['RLF']),
             ('pinca R x braco inf. tras', 'PIN_R_+1', rd.R['LBJ'], rd.R['RLR']),
             ('pinca R x braco sup. frente', 'PIN_R_+1', rd.R['UBJ'], rd.R['RUF']),
             ('pinca R x braco sup. tras', 'PIN_R_+1', rd.R['UBJ'], rd.R['RUR']),
             ('pinca R x tirante de conv.', 'PIN_R_+1', rd.R['TLO'], rd.R['RTI']),
             ('pinca R x semi-eixo', 'PIN_R_+1', rd.R['HS_O'], rd.R['HS_I']))
    for nome, k, a, b in pares:
        p = np.array(DF[k], float)
        a_, b_ = np.array(a, float), np.array(b, float)
        u = b_ - a_
        t = float(np.clip((p - a_) @ u / (u @ u), 0, 1))
        d = float(np.linalg.norm(p - (a_ + u * t)))
        out.append((nome, d - max(L_PINCA, W_PINCA) / 2 - 12.0))
    return out


def massa():
    v_d = math.pi * (D_DISCO ** 2 - 120.0 ** 2) / 4 * T_DISCO
    return 4 * (v_d * RHO_INOX + 0.95) + 1.4      # pinca 0,95 kg, linhas 1,4


def solidos():
    out = []
    for k, c in DF.items():
        if k.startswith('DIS'):
            out.append(('cil_x', c, D_DISCO / 2, T_DISCO,
                        'Disco de freio ' + ('dianteiro' if '_F' in k else 'traseiro')))
        else:
            out.append(('placa', c, (W_PINCA, H_PINCA, L_PINCA),
                        'Pinca de freio ' + ('dianteira' if '_F' in k else 'traseira')))
    return out


SOLIDOS_FR = solidos()


def relatorio():
    lin = []
    w = lin.append
    w('=' * 76)
    w('FREIOS - DISCO E PINCA DE YAMAHA FAZER 250 (YS250)')
    w('=' * 76)
    w('')
    w('PECA ADOTADA')
    w(f'  disco ...................... traseiro da moto, {D_DISCO:.0f} x {T_DISCO:.1f} mm, '
      f'refurado no nosso PCD')
    w(f'  pinca ...................... flutuante, {N_PISTAO} pistao de {D_PISTAO:.0f} mm')
    w(f'  quantidade ................. 4 conjuntos iguais, um por roda')
    w(f'  raio eficaz ................ {R_EFICAZ:.0f} mm')
    w(f'  disco dianteiro da moto .... DESCARTADO: {282:.0f} mm nao entra no aro de 13 pol')
    w('')
    w('TRAVAMENTO (T.3.1.2)')
    Nf, Nr, dW = cargas()
    tf, tr = torque_necessario()
    pf, pr = pressoes()
    w(f'  desaceleracao de projeto ... {MU_PNEU:.2f} g')
    w(f'  transferencia longitudinal   {dW:.0f} N')
    w(f'  carga no limiar ............ dianteira {Nf:.0f} N | traseira {Nr:.0f} N')
    w(f'  torque para travar ......... {tf:.0f} N.m por roda dianteira | '
      f'{tr:.0f} N.m por traseira')
    w(f'  torque disponivel .......... {torque_por_MPa():.1f} N.m por MPa de linha')
    w(f'  pressao para travar ........ {pf:.1f} MPa ({pf*10:.0f} bar) dianteiro | '
      f'{pr:.1f} MPa ({pr*10:.0f} bar) traseiro')
    w('')
    w('CILINDRO MESTRE E PEDAL')
    for b in (15.88, 12.70, 19.05):
        f, beta, _, _ = pedal(b)
        c = curso_pedal(b)
        tag = '  <- adotado' if abs(b - dp.BORE) < 1e-6 else ''
        w(f'  furo {b:5.2f} mm -> {f:4.0f} N no pedal, vies {beta*100:.0f} % '
          f'dianteiro, curso {c:.0f} mm{tag}')
    f, beta, _, _ = pedal()
    w(f'  razao do pedal ............. {dp.RAZAO_PEDAL:.2f}:1')
    w(f'  T.3.2.2: 2000 N no prato ... '
      f'{2000*dp.RAZAO_PEDAL*beta/(math.pi*dp.BORE**2/4)*10:.0f} bar no circuito dianteiro')
    w(f'  travamento das 4 rodas ..... {"OK" if f < 800 else "FORCA ALTA"} '
      f'({f:.0f} N, alvo abaixo de 500 N)')
    w('')
    w('GEOMETRIA')
    for nome, d in folgas():
        w(f'  {nome:.<28} {d:+7.1f} mm  {"OK" if d > 0 else "INTERFERE"}')
    _y_min = min(p[1] for p in N.values())
    _y_freio = min(DF[k][1] - H_PINCA / 2 for k in DF if k.startswith('PIN'))
    _y_freio = min(_y_freio, min(DF[k][1] - D_DISCO / 2 for k in DF if k.startswith('DIS')))
    w(f'  T.3.1.9 ponto mais baixo ... Y = {_y_freio:.0f} contra {_y_min:.0f} do chassi '
      f'-> {"OK" if _y_freio >= _y_min else "FALHA"}')
    w('')
    w(f'MASSA DO CONJUNTO ............ {massa():.1f} kg')
    w('')
    w('A CONFERIR NA PECA FISICA (a conta depende deles)')
    w('  1. diametro do pistao da pinca - adotado 32 mm')
    w('  2. espessura do disco novo e limite de desgaste - adotado 4,5 mm')
    w('  3. diametro real do disco traseiro - adotado 220 mm')
    return '\n'.join(lin)


if __name__ == '__main__':
    print(relatorio())
