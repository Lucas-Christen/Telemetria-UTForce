# -*- coding: utf-8 -*-
"""
Gera a documentacao do chassi para o Obsidian, LENDO O ESTADO REAL do projeto.

Por que gerada e nao escrita a mao: a parte de "aprovado / falta verificar"
envelhecia a cada mudanca de geometria.  Aqui ela sai de check_rules.py, de
gabarito.py, de massas.py, de molas.py e do estado_fem.json - as mesmas fontes
que decidem se o carro passa.  Rodar este arquivo de novo atualiza tudo.

    python docs_obsidian.py [pasta_de_saida]

Sem argumento, escreve em ./obsidian_chassi/.
"""
import io, json, os, sys, contextlib, datetime, importlib

HOJE = datetime.date.today().strftime('%d/%m/%Y')


# ---------------------------------------------------------------- estado real
def estado_regras():
    """roda check_rules.py e devolve (OK, FAIL, WARN)"""
    ns = {'__name__': '__docs__'}
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(open('check_rules.py').read(), 'check_rules.py', 'exec'), ns)
    except SystemExit:
        pass
    return ns['OK'], ns['FAIL'], ns.get('WARN', [])


def estado_gabarito():
    import gabarito as gb
    z0, z1 = gb.alvo(), gb.entrada()
    segs = gb.segmentos()
    pior = None
    for z in range(int(z0), int(z1) + 1, 10):
        h, y0, lbl = gb.janela(segs, float(z))
        if pior is None or h < pior[1]:
            pior = (float(z), h, y0, lbl)
    falhas = gb.varredura(z0, z1, verbose=False)
    return dict(z0=z0, z1=z1, pior=pior, falhas=len(falhas), exigido=gb.ALT)


def estado_massa():
    import massas
    return dict(itens=massas.ITENS, total=massas.M, cg=massas.Y, cz=massas.Z,
                chassi=massas.M_CHASSI)


def estado_molas():
    import molas, io as _io, contextlib as _c
    buf = _io.StringIO()
    with _c.redirect_stdout(buf):
        try:
            molas.main()
        except AttributeError:
            exec(compile(open('molas.py').read(), 'molas.py', 'exec'), {'__name__': '__docs__'})
    return buf.getvalue()


# ---------------------------------------------------------------- utilidades
def fm(titulo, tags):
    return ('---\n'
            f'title: {titulo}\n'
            f'tags: [{", ".join(tags)}]\n'
            f'atualizado: {HOJE}\n'
            'gerado_por: docs_obsidian.py\n'
            '---\n\n')


def aviso():
    return ('> [!warning] Nota gerada automaticamente\n'
            '> Este arquivo e reescrito por `docs_obsidian.py`, que le o estado real do\n'
            '> projeto. Nao edite a mao: a proxima geracao apaga. Para mudar o conteudo,\n'
            '> mude a geometria ou a checagem que o alimenta.\n\n')


def escreve(pasta, nome, texto):
    caminho = os.path.join(pasta, nome)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, 'w', encoding='utf-8') as fh:
        fh.write(texto)
    return caminho


# ---------------------------------------------------------------- pendencias
# Esta e a UNICA lista escrita a mao do conjunto, porque nao existe checagem
# automatica para o que ainda nao foi modelado.  Cada linha diz o que falta, de
# quem e a regra e onde isso vai ser resolvido.
PENDENTE = [
    ('mecanica', 'Fase 8', 'Barra estabilizadora dianteira',
     'molas.py pede 180 N.m/grau: barra macica de 14 mm, 347 mm livres, bracos de 60 mm',
     'dimensionada, nao desenhada'),
    ('mecanica', 'Fase 8', 'Reservatorios e linhas de freio', 'T.3.1', 'nao modelado'),
    ('mecanica', 'Fase 8', 'Suporte do BOTS e da luz de freio', 'T.3.2, EV.5.6', 'nao modelado'),
    ('mecanica', 'Fase 8', 'Batentes de direcao e de curso', 'V.3.2.4', 'nao modelado'),
    ('mecanica', 'Fase 8', 'Terminais rotulares em duplo cisalhamento', 'V.3.1.5', 'nao modelado'),
    ('mecanica', 'Fase 8', 'Fixacao de roda', 'V.4.2.1', 'nao modelado'),
    ('mecanica', 'Fase 8', 'Confirmar que os +-25 mm sao curso de RODA', 'V.3.1.1', 'a confirmar'),
    ('mecanica', 'Fase 9', 'Jacking point traseiro', 'VE.2.1',
     'conflita com os caixotes do pack; resolver junto da Fase 4'),
    ('mecanica', 'Fase 9', 'Push bar', 'VE.2.2', 'nao modelado'),
    ('mecanica', 'Fase 9', 'Numeros, nome da escola, area de 250 x 200 mm no nariz',
     'VE.3', 'nao modelado'),
    ('mecanica', 'Fase 4', 'Pack em 3 modulos ou mais', 'EV.5.1.1',
     'adiado por decisao; recuperar o volume perdido na Fase 7'),
    ('estrutural', 'FEA', 'Orelhas de cinto - 15 kN e 30 kN', 'T.2.4.3, F.7.9.1.a',
     'a treliça passa; a ORELHA em si pede FEA de solido'),
    ('estrutural', 'FEA', 'Fixacao do head restraint - 900 N tras / 300 N lateral',
     'T.2.8.4', 'FEA de solido'),
    ('estrutural', 'FEA', 'Orelhas de suspensao', '-', 'FEA de solido'),
    ('estrutural', 'FEA', 'Pontos de fixacao do pack - 15 kN cada', 'F.10.5.7.b',
     'FEA de solido'),
    ('fabricacao', '-', '37 cruzamentos de meio de vao no chassi', 'F.3',
     'fabricaveis; exigem corte e solda topo a topo, declarar no SES'),
    ('submissao', 'PS', 'SES com a geometria final', 'F.2', 'nao iniciado'),
    ('submissao', 'PS', 'Relatorio do atenuador (IAD)', 'F.8.8.1',
     'o atenuador e custom: vale um ano de competicao'),
    ('eletrica', '-', 'Todo o sistema de tracao, AMS, IMD, TSAL, shutdown',
     'EV.1 a EV.11', 'fora do escopo mecanico; nao auditado aqui'),
]


def main(saida='obsidian_chassi'):
    print('lendo o estado do projeto...')
    OK, FAIL, WARN = estado_regras()
    gab = estado_gabarito()
    mas = estado_massa()
    fem = json.load(open('estado_fem.json', encoding='utf-8'))
    import chassis_def as cd
    import susp_def as sd
    import protecoes as pr
    import piloto as pl
    import atenuador as at
    P = cd.P

    os.makedirs(saida, exist_ok=True)
    feitos = []

    # ---------------------------------------------------------- 00 indice
    t = fm('Chassi FSAE EV 2027', ['chassi', 'indice'])
    t += aviso()
    t += '# Chassi FSAE EV 2027\n\n'
    t += (f'Monocoque nao; treliça de aço 4130. Regulamento **FSAE Rules 2027 v1.0**.\n'
          f'Estado em {HOJE}: **{len(OK)} aprovacoes, {len(FAIL)} reprovacoes**'
          f'{", " + str(len(WARN)) + " avisos" if WARN else ""}.\n\n')
    t += '## Notas\n\n'
    for n in ('01 - Estado de conformidade', '02 - Geometria e cotas',
              '03 - Suspensao dianteira', '04 - Traseira e transmissao',
              '05 - Piloto e ergonomia', '06 - Protecoes',
              '07 - Estrutura de impacto frontal', '08 - Analise estrutural',
              '09 - Massa, CG e tilt', '10 - Decisoes descartadas',
              '11 - Ferramentas do projeto'):
        t += f'- [[{n}]]\n'
    t += ('\n## Numeros de cabeceira\n\n'
          f'| | |\n|---|---|\n'
          f'| massa total | {mas["total"]:.1f} kg |\n'
          f'| distribuicao | {100*(1-P["DIST_F"]):.0f} % traseira |\n'
          f'| altura de CG | {mas["cg"]:.0f} mm |\n'
          f'| rigidez torcional | {fem["torcao_carga"]:.0f} N.m/grau |\n'
          f'| entre-eixos | {P["WHEELBASE"]:.0f} mm |\n'
          f'| bitola dian./tras. | {P["TRACK_F"]:.0f} / {P["TRACK_R"]:.0f} mm |\n')
    feitos.append(escreve(saida, '00 - Chassi FSAE EV 2027.md', t))

    # ---------------------------------------------------------- 01 conformidade
    t = fm('Estado de conformidade', ['chassi', 'regulamento', 'estado'])
    t += aviso()
    t += '# Estado de conformidade\n\n'
    t += (f'Gerado de `check_rules.py`, `gabarito.py` e `estado_fem.json`.\n\n'
          f'**{len(OK)} aprovacoes · {len(FAIL)} reprovacoes'
          f'{" · " + str(len(WARN)) + " avisos" if WARN else ""}**\n\n')

    if FAIL:
        t += '## Reprovando agora\n\n'
        for a, d, v in FAIL:
            t += f'- **{a}** — {d}\n  - `{v}`\n'
        t += '\n'
    else:
        t += '> [!success] Nenhuma reprovacao\n> Todas as checagens automaticas passam.\n\n'

    if WARN:
        t += '## Avisos\n\n'
        for a, d, v in WARN:
            t += f'- **{a}** — {d}\n  - `{v}`\n'
        t += '\n'

    t += '## Falta verificar\n\n'
    t += ('O que segue **nao tem checagem automatica** porque ainda nao foi modelado ou\n'
          'porque exige analise que o modelo de barras nao faz. E a lista real de\n'
          'pendencias do projeto.\n\n')
    for cat in ('mecanica', 'estrutural', 'fabricacao', 'submissao', 'eletrica'):
        linhas = [p for p in PENDENTE if p[0] == cat]
        if not linhas:
            continue
        t += f'### {cat.capitalize()}\n\n| fase | item | regra | estado |\n|---|---|---|---|\n'
        for _, fase, item, regra, est in linhas:
            t += f'| {fase} | {item} | {regra} | {est} |\n'
        t += '\n'

    t += '## Aprovado — lista completa\n\n'
    t += f'| regra | o que foi verificado | medido |\n|---|---|---|\n'
    for a, d, v in OK:
        t += f'| `{a}` | {d} | {v} |\n'
    t += '\n'

    t += '## Gabarito de secao interna (T.1.2)\n\n'
    p = gab['pior']
    t += (f'O ensaio nao e uma cota, e um gabarito de {gab["exigido"]:.0f} mm de altura que\n'
          f'ANDA de Z = {gab["z1"]:.0f} ate Z = {gab["z0"]:.0f}.\n\n'
          f'- planos reprovando: **{gab["falhas"]}**\n'
          f'- plano mais apertado: Z = {p[0]:.0f}, janela de **{p[1]:.0f} mm** '
          f'(base em Y = {p[2]:.0f}), limitada por "{p[3]}"\n'
          f'- folga sobre o exigido: **{p[1]-gab["exigido"]:.1f} mm**\n\n'
          '> [!danger] Margem de milimetros\n'
          '> E por causa desses poucos milimetros que **todo painel e montado por FORA**\n'
          '> do tubo em que se apoia. Chapa montada por dentro reprova o carro.\n\n')
    feitos.append(escreve(saida, '01 - Estado de conformidade.md', t))

    # ---------------------------------------------------------- 02 geometria
    t = fm('Geometria e cotas', ['chassi', 'geometria'])
    t += aviso()
    t += '# Geometria e cotas\n\n'
    t += ('Fonte unica: `chassis_def.py`. Sistema de coordenadas: **X** lateral (+ direita),\n'
          '**Y** vertical (+ cima, 0 = solo), **Z** longitudinal (+ para tras, 0 = eixo\n'
          'dianteiro).\n\n## Parametros principais\n\n| parametro | valor |\n|---|---|\n')
    for k in ('WHEELBASE', 'TRACK_F', 'TRACK_R', 'TIRE_R', 'Z_FBH', 'Z_FH', 'Z_MH',
              'Z_RS', 'Z_REAR', 'Y_FLOOR', 'Y_MH_TOP', 'Y_FH_TOP', 'BEND_R',
              'SEAT_ANGLE', 'Y_AXLE'):
        if k in P:
            t += f'| `{k}` | {P[k]} |\n'
    t += '\n## Bitolas de tubo\n\n| classe | secao | parede |\n|---|---|---|\n'
    for c, (kind, d, w) in cd.TUBES.items():
        t += f'| `{c}` | {"redondo" if kind == "round" else "quadrado"} {d} mm | {w} mm |\n'
    t += f'\n## Contagem\n\n- nos definidos: **{len(cd.N)}**\n'
    t += f'- membros: **{len(cd.M)}**\n- arcos: **{len(cd.HOOPS)}**\n'
    t += f'- massa so de tubo: **{mas["chassi"]:.1f} kg**\n'
    feitos.append(escreve(saida, '02 - Geometria e cotas.md', t))

    # ---------------------------------------------------------- 03 dianteira
    t = fm('Suspensao dianteira', ['chassi', 'suspensao'])
    t += aviso()
    t += '# Suspensao dianteira\n\n'
    t += ('Duplo A com push rod e balancim, amortecedor na baia lateral. Hardpoints em\n'
          '`susp_def.py`; a cinematica e resolvida por pose de corpo rigido, nao por\n'
          'formula fechada.\n\n## Hardpoints (lado direito)\n\n| ponto | X | Y | Z |\n|---|---|---|---|\n')
    for k in ('LFP', 'LRP', 'LBJ', 'UFP', 'URP', 'UBJ', 'PRR', 'RA1', 'RA2',
              'DR', 'DB', 'ITR', 'OTR', 'WC'):
        if k in sd.NS:
            p = sd.NS[k]
            t += f'| `{k}` | {p[0]:.1f} | {p[1]:.1f} | {p[2]:.1f} |\n'
    t += ('\n## Por que o balancim fica onde fica\n\n'
          'O balancim encostado no arco frontal e o caminho de carga mais curto do carro.\n'
          'Tres layouts alternativos foram construidos e medidos por inteiro, e todos\n'
          'sairam piores — ver [[10 - Decisoes descartadas]].\n\n'
          'O preco e que a ponta do braco do push rod chega a X = 137, dentro dos 175 mm\n'
          'do gabarito de T.1.2, ou seja dentro do cockpit para efeito de T.1.3.3. Isso se\n'
          'resolve com a caixa de protecao descrita em [[06 - Protecoes]].\n')
    feitos.append(escreve(saida, '03 - Suspensao dianteira.md', t))

    # ---------------------------------------------------------- 04 traseira
    import rear_def as rd
    import transmissao as tr
    t = fm('Traseira e transmissao', ['chassi', 'transmissao'])
    t += aviso()
    t += '# Traseira e transmissao\n\n'
    T_roda, F, g_, vmax = tr.desempenho()
    t += (f'Motor **{tr.MOTOR["nome"]}** atravessado, atras do corta-fogo, acionando um\n'
          f'eixo de motocarga com diferencial por duas correntes #520.\n\n'
          f'| | |\n|---|---|\n'
          f'| potencia / torque | {tr.MOTOR["P"]/1000:.1f} kW / {tr.MOTOR["T"]:.1f} N.m |\n'
          f'| corrente 1 | {tr.Z2}/{tr.Z1} = {tr.Z2/tr.Z1:.2f} |\n'
          f'| corrente 2 | {tr.Z4}/{tr.Z3} = {tr.Z4/tr.Z3:.2f} |\n'
          f'| relacao total | {tr.RELACAO:.2f}:1 |\n'
          f'| torque na roda | {T_roda:.0f} N.m |\n'
          f'| velocidade maxima | {vmax:.0f} km/h |\n\n'
          '## Por que diferencial e nao eixo solido\n\n'
          'Sem diferencial as duas rodas traseiras giram travadas e arrastam na curva:\n'
          f'{tr.arrasto(9.0, 40.0)/1000:.1f} kW queimados num raio de 9 m a 40 km/h, de um motor\n'
          f'de {tr.MOTOR["P"]/1000:.0f} kW.\n')
    feitos.append(escreve(saida, '04 - Traseira e transmissao.md', t))

    # ---------------------------------------------------------- 05 piloto
    t = fm('Piloto e ergonomia', ['chassi', 'ergonomia', 'piloto'])
    t += aviso()
    t += '# Piloto e ergonomia\n\n'
    ang = pl.ANG_CABECA
    t += (f'| | |\n|---|---|\n'
          f'| angulo do encosto | {P["SEAT_ANGLE"]:.0f} graus (Posicao Reclinada, T.2.1.e) |\n'
          f'| arnes | {pl.PONTOS_ARNES} pontos (T.2.3.1) |\n'
          f'| quadril | Z = {pl.HIP[2]:.0f}, Y = {pl.HIP[1]:.0f} |\n'
          f'| head restraint | frente em Z = {pl.Z_HR_FRENTE:.0f}, espuma de {pl.T_ESPUMA:.0f} mm |\n'
          f'| tombo da cabeca apoiada | {ang:.0f} grau(s) |\n'
          f'| faixa de estaturas | 1,60 a 1,86 m |\n'
          f'| ajuste da pedaleira | {__import__("dir_ped").CURSO_AJUSTE:.0f} mm |\n\n'
          '## O erro que a conta invertida pegou\n\n'
          'O head restraint estava posicionado por cota de regulamento, nao por onde a\n'
          'cabeca de fato para. Em Z = 1062 o piloto teria de tombar a cabeca **45 graus**\n'
          'para encostar — ou seja, o pescoco segurava a cabeca a corrida inteira.\n\n'
          'A espuma foi para Z = 1000 e o encosto de 35 para 40 graus. A cabeca passou a\n'
          f'descansar com **{ang:.0f} grau** de tombo, o cotovelo abriu de 105 para 115 graus e a\n'
          'folga de F.5.6.4.a subiu de 30,4 para 53,8 mm.\n')
    feitos.append(escreve(saida, '05 - Piloto e ergonomia.md', t))

    # ---------------------------------------------------------- 06 protecoes
    t = fm('Protecoes', ['chassi', 'protecoes', 'regulamento'])
    t += aviso()
    t += '# Protecoes (Fase 7)\n\n'
    t += (f'Massa total: **{pr.massa():.1f} kg**.\n\n'
          '| item | regra | material |\n|---|---|---|\n'
          f'| 2 protetores de corrente, anel fechado, {pr.W_PROT:.0f} mm | T.5.2.7 / T.5.2.2 | aco {pr.T_ACO:.2f} mm |\n'
          f'| 2 finger guards, furos de {pr.D_FURO_GUARDA:.0f} mm | T.5.2.10 | aluminio {pr.T_GUARDA:.1f} mm |\n'
          f'| caixa do balancim, 5 faces por lado | T.1.3.3 | aluminio {pr.T_PAINEL:.1f} mm |\n'
          f'| laterais do footbox | T.1.3.3 / T.1.7 | aluminio {pr.T_PAINEL:.1f} mm |\n'
          f'| sanfona da cremalheira (Ø{pr.D_SANFONA:.0f}) e capa da coluna (Ø{pr.D_CAPA:.0f}) | T.1.3.3 | — |\n'
          f'| fechamento do assoalho | T.1.7 | aluminio {pr.T_PAINEL:.1f} mm |\n'
          f'| 2 furos de dreno de {pr.D_DRENO:.0f} mm | T.5.5.4 | — |\n'
          f'| corta-fogo em Z = {pr.Z_FW:.1f} | T.1.8 | aluminio, aterrado |\n\n'
          '## Regra de montagem que vale para tudo\n\n'
          'Todo painel monta **por fora** do tubo — menos a lateral do footbox, que monta\n'
          'por dentro porque por fora ela batia na barra de direcao (-8,0 mm) e nas duas\n'
          'pernas traseiras das bandejas (-7,3 e -6,8 mm).\n\n'
          '## Passagens previstas\n\n'
          'As bandejas, a barra de direcao e o push rod **atravessam** a lateral do footbox\n'
          'por definicao: os pivos deles ficam nela. Sao rasgos com sanfona, nao choques, e\n'
          'a verificacao os lista separado dos conflitos.\n')
    feitos.append(escreve(saida, '06 - Protecoes.md', t))

    # ---------------------------------------------------------- 07 atenuador
    t = fm('Estrutura de impacto frontal', ['chassi', 'impacto', 'regulamento'])
    t += aviso()
    t += '# Estrutura de impacto frontal (F.8)\n\n```\n' + at.relatorio() + '\n```\n'
    feitos.append(escreve(saida, '07 - Estrutura de impacto frontal.md', t))

    # ---------------------------------------------------------- 08 estrutural
    t = fm('Analise estrutural', ['chassi', 'fem', 'estrutural'])
    t += aviso()
    t += '# Analise estrutural\n\n'
    t += (f'FEM de barra de 12 graus de liberdade com alivio inercial.\n\n'
          f'| | |\n|---|---|\n'
          f'| rigidez torcional (ponto de carga) | **{fem["torcao_carga"]:.0f} N.m/grau** |\n'
          f'| rigidez torcional (base do arco frontal) | {fem["torcao_arco"]:.0f} N.m/grau |\n\n')
    servico = [c for c in fem['casos'] if not c['caso'].startswith(('T.2', 'F.7', 'F.10', 'F.8'))]
    prova = [c for c in fem['casos'] if c['caso'].startswith(('T.2', 'F.7', 'F.10', 'F.8'))]
    t += '## Casos de servico\n\n| caso | membro critico | tensao | margem no tubo | margem na solda |\n|---|---|---|---|---|\n'
    for c in servico:
        t += (f'| {c["caso"]} | {c["membro"]} | {c["tensao"]:.0f} MPa | '
              f'{c["m_tubo"]:.2f}x | {c["m_solda"]:.2f}x |\n')
    pior = min(servico, key=lambda c: c['m_solda']) if servico else None
    if pior:
        t += (f'\n> [!note] Caso dimensionante\n'
              f'> **{pior["caso"]}**, em "{pior["membro"]}": {pior["tensao"]:.0f} MPa,\n'
              f'> margem de {pior["m_solda"]:.2f}x na regiao soldada.\n\n')
    t += '## Cargas de prova do regulamento\n\n| caso | membro critico | tensao | margem na solda |\n|---|---|---|---|\n'
    for c in prova:
        t += f'| {c["caso"]} | {c["membro"]} | {c["tensao"]:.0f} MPa | {c["m_solda"]:.2f}x |\n'
    t += ('\n> [!warning] Estas sao cargas de PROVA, nao de servico\n'
          '> Margens abaixo de 1 aqui significam que a **orelha** — nao a treliça — precisa\n'
          '> de analise de solido e provavelmente de reforco local. Ver a lista em\n'
          '> [[01 - Estado de conformidade]].\n')
    feitos.append(escreve(saida, '08 - Analise estrutural.md', t))

    # ---------------------------------------------------------- 09 massa
    t = fm('Massa, CG e tilt', ['chassi', 'massa'])
    t += aviso()
    t += '# Massa, CG e tilt\n\n| item | massa (kg) | Y (mm) | Z (mm) |\n|---|---|---|---|\n'
    for n, m, y, z in mas['itens']:
        t += f'| {n} | {m:.1f} | {y:.0f} | {z:.0f} |\n'
    t += f'| **total** | **{mas["total"]:.1f}** | **{mas["cg"]:.0f}** | **{mas["cz"]:.0f}** |\n\n'
    import math
    lim = P['TRACK_R'] / 2 / math.tan(math.radians(60.0))
    ang = math.degrees(math.atan(P['TRACK_R'] / 2 / mas['cg']))
    t += (f'## Tilt test (IN.11.2)\n\n'
          f'- inclinacao atingida: **{ang:.1f} graus** (exige 60)\n'
          f'- altura de CG maxima admissivel: **{lim:.0f} mm**\n'
          f'- margem: **{lim - mas["cg"]:.0f} mm**\n\n'
          '> [!tip] Vigiar sempre\n'
          '> Rode `massas.py` depois de cada mudanca e pare se o CG passar de 320 mm.\n')
    feitos.append(escreve(saida, '09 - Massa, CG e tilt.md', t))

    # ---------------------------------------------------------- 10 descartadas
    t = fm('Decisoes descartadas', ['chassi', 'decisoes'])
    t += aviso()
    t += ('# Decisoes descartadas\n\n'
          'O que foi construido, medido e jogado fora. Existe para nao ser tentado de novo.\n\n'
          '## Suspensao dianteira sobre o teto do footbox (estilo F2)\n\n'
          'Num F2 o teto e um deck de carbono largo e plano. Aqui sao dois tubos de 25 mm\n'
          'subindo inclinados com 300 mm de vao. Exigiu tripe, dois tirantes, push rod de\n'
          '585 mm, e o braco do arco virou caminho de carga.\n\n'
          '- margem de solda no meio-fio: 0,96x -> **0,91x**\n'
          '- conjunto **190 mm mais alto**, cinco membros a mais por lado\n\n'
          'Duas amarras geometricas que sairam dessa tentativa e valem guardar:\n\n'
          '1. O push rod **nao pode** apontar para a linha de centro: indo da rotula inferior\n'
          '   (X = 490) a um balancim em X = 130 ele cruza o braco do arco em X = 158.\n'
          '2. Com o amortecedor deitado em Z o eixo do balancim fica **obrigatoriamente**\n'
          '   horizontal, porque tem de ser perpendicular aos dois ao mesmo tempo. Dai o\n'
          '   braco do amortecedor so ir para dentro se subir junto: 35 mm para dentro\n'
          '   custam 49 mm de altura.\n\n'
          '## Balancim com o braco do push rod virado para a frente\n\n'
          'Tentativa de tirar a ponta de dentro de |X| = 175 sem subir nada. Nessa\n'
          'inclinacao o push rod chega a X = 258 ja em Y = 478, que e por onde o\n'
          'amortecedor corre: **colisao de 38,9 mm** em curso pleno.\n\n'
          '## Balancim por fora do amortecedor\n\n'
          'Geometricamente o melhor dos tres: um unico par apertado em toda a varredura.\n'
          'Mas tira o balancim de junto do arco frontal e o apoio vira balanco sobre o\n'
          'footbox.\n\n'
          '| apoio do mancal | tensao no meio-fio | margem de solda |\n|---|---|---|\n'
          '| pe vertical no suporte do anteparo | 386 MPa | 0,47x |\n'
          '| duas pernas ate a longarina inferior | 354 MPa | 0,51x |\n\n'
          'E a rigidez torcional caiu de 3161 para **2973 N.m/grau**.\n\n'
          '## Amortecedor direto na bandeja, sem balancim\n\n'
          'Medido e descartado no papel: com o topo na lateral do footbox (X = 245) a\n'
          'relacao de movimento cai para 0,19, ou o amortecedor deita 59 graus e cai para\n'
          '0,29. Para chegar a 0,55 o topo teria de ficar em X = 419 — 175 mm para fora da\n'
          'lateral, numa torre em balanco dentro da caixa de roda. O chassi e estreito\n'
          'demais em relacao a bitola. E por isso que o carro tem balancim.\n\n'
          '## Recuar o banco 67 mm (Fase 1, opcao A)\n\n'
          'Passava em F.5.6.6 mas punha o capacete 11,4 mm DENTRO do santo antonio. O que\n'
          'amarrava era o head restraint, nao o arco. Trocado por avancar o anteparo 80 mm.\n')
    feitos.append(escreve(saida, '10 - Decisoes descartadas.md', t))

    # ---------------------------------------------------------- 11 ferramentas
    FERR = [
        ('chassis_def.py', 'fonte unica da geometria do chassi: nos, membros, bitolas'),
        ('susp_def.py', 'hardpoints da suspensao dianteira e cinematica'),
        ('rear_def.py', 'traseira: diferencial, semi-eixos, bercos'),
        ('transmissao.py', 'relacoes, desempenho e o custo do eixo travado'),
        ('dir_ped.py', 'coluna, volante, cremalheira, pedaleira e cilindros mestre'),
        ('piloto.py', 'modelo do piloto, cintos e head restraint'),
        ('atenuador.py', 'placa anti-intrusao e atenuador de impacto (F.8)'),
        ('protecoes.py', 'scatter shields, finger guards, assoalho e corta-fogo'),
        ('molas.py', 'molas, frequencias, balanco de rolagem e barra estabilizadora'),
        ('massas.py', 'tabela de massas, CG e tilt test'),
        ('check_rules.py', 'TODAS as checagens de regulamento automatizadas'),
        ('gabarito.py', 'gabarito de secao interna de T.1.2, como ensaio que ANDA'),
        ('verificacao.py', 'folga com a suspensao em curso — chassi, moveis e paineis'),
        ('interf_solidos.py', 'interferencia volumetrica entre solidos do CAD'),
        ('build_car.py', 'exporta o STEP do carro completo, com nome em cada corpo'),
        ('build_car_lib.py', 'a montagem em si — o STEP e a verificacao veem os mesmos corpos'),
        ('build_freecad.py', 'macro do FreeCAD: gera a treliça com rotulo em cada tubo'),
        ('render_car.py', 'vistas em PNG'),
        ('fem/torsao.py', 'rigidez torcional'),
        ('fem/cargas.py', 'casos de carga de servico e de prova'),
        ('docs_obsidian.py', 'gera esta documentacao'),
    ]
    t = fm('Ferramentas do projeto', ['chassi', 'ferramentas'])
    t += aviso()
    t += ('# Ferramentas do projeto\n\n'
          'Toda a geometria e parametrica e nasce de `chassis_def.py`. Mudar um numero la\n'
          'propaga para o CAD, para a FEM e para as checagens.\n\n'
          '| arquivo | o que faz |\n|---|---|\n')
    for a, d in FERR:
        t += f'| `{a}` | {d} |\n'
    t += ('\n## Ordem de verificacao depois de qualquer mudanca\n\n'
          '```\npython check_rules.py        # regulamento\n'
          'python gabarito.py           # T.1.2\n'
          'python build_car.py          # CAD\n'
          'python interf_solidos.py     # interferencia estatica\n'
          'python verificacao.py        # folga em curso\n'
          'cd fem && python torsao.py && python cargas.py\n'
          'python massas.py             # CG e tilt\n'
          'python docs_obsidian.py      # esta documentacao\n```\n')
    feitos.append(escreve(saida, '11 - Ferramentas do projeto.md', t))

    print(f'{len(feitos)} notas em {os.path.abspath(saida)}')
    for f in feitos:
        print('  ', os.path.basename(f))
    return feitos


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'obsidian_chassi')
