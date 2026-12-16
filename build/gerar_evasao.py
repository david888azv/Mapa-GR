#!/usr/bin/env python3
"""
MAPA-GR v2.13 — evasão por curso (Indicadores de Trajetória do INEP).

Lê as planilhas dos "Indicadores de Trajetória da Educação Superior", uma por
turma de ingresso (2010 a 2021; cada uma acompanhada até o último ano da sua
edição: 2010→2019, 2011→2020, …, 2015→2024 e 2016–2021→2025), e grava:
- docs/dados/evasao.json: UMA linha por curso do app (código e-MEC `cc` =
  CO_CURSO do INEP), sem contagens, e a lista das turmas com a cobertura;
- docs/dados/evasao_<turma>.json: as contagens da turma, alinhadas às linhas de
  evasao.json (null onde o curso não tem a turma). A página só baixa as turmas
  marcadas.

    python3 build/gerar_evasao.py                       # planilhas no lugar de sempre
    python3 build/gerar_evasao.py --trajetoria <pasta>  # outra pasta com os .xlsx

Fonte: gov.br/inep → Dados abertos → Indicadores educacionais →
Indicadores de Trajetória da Educação Superior
(download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/
indicadores_trajetoria_es_2016-2025.zip etc.; a turma de 2015 vem de
indicadores_trajetoria_es_2015_2024.zip e as de 2010 a 2014 de
"Indicadores_Fluxo_ES_<turma>_<fim>.zip", no mesmo formato).
Se existir <pasta>/cache/<planilha>.pkl (pandas), é lido no lugar do .xlsx.

O QUE SAI DE CADA FONTE
- Do INEP (planilha de trajetória), na linha do ÚLTIMO ano de referência da turma:
  ingressantes e, somados ano a ano, concluintes, desistentes e falecidos (até o fim,
  até o fim do 1º ano e até o fim do prazo de integralização); nome do curso;
  grau (bacharelado/licenciatura/tecnológico) e modalidade.
- Do app (docs/dados/<área>.json), no registro do ciclo Enade mais recente do curso:
  grande área, área de avaliação, sigla e nome da IES, categoria administrativa e
  UF; e o CPC (faixa e contínuo) do ciclo mais recente que TEM CPC.
  A UF vem do app porque a planilha do INEP deixa os cursos EAD sem UF.

As taxas NÃO são gravadas: a página as recalcula das contagens, somando os
cursos do recorte (TDA = desistentes / (ingressantes − falecidos), idem TCA).
Conferido aqui: a conta reproduz a TDA e a TCA que o INEP publica, curso a curso.

Cuidado de leitura (metodologia do INEP): no recorte por curso, quem troca de
curso, mesmo dentro da mesma IES, conta como desistente.
"""
import argparse
import glob
import json
import os
import unicodedata
from datetime import datetime

import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, 'docs', 'dados')
TRAJ_PADRAO = os.path.join(BASE, '..', 'indicadores_fluxo_inep', 'trajetoria')
# microdados do Censo (cadastro de cursos) das turmas usadas na aba Menor evasão
CENSO_PADRAO = os.path.join(BASE, '..', 'censo_sup', 'cache')
# opções de turmas da aba Menor evasão (o <select id="mnTurmas"> de evasao.html)
RECORTES_MENOR = ((2013, 2017), (2010, 2017), (2010, 2012), (2016, 2017))
# turma de ingresso -> último ano de acompanhamento da edição do INEP
COORTES = {2010: 2019, 2011: 2020, 2012: 2021, 2013: 2022, 2014: 2023, 2015: 2024,
           2016: 2025, 2017: 2025, 2018: 2025, 2019: 2025, 2020: 2025, 2021: 2025}
VERSAO = '2.16.1'
ORDEM_GA = ['exatas', 'biologicas', 'engenharias', 'saude', 'agrarias',
            'sociais', 'humanas', 'letras', 'tecnologos']
FONTE_URL = ('https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/'
             'indicadores-educacionais/indicadores-de-trajetoria-da-educacao-superior')


def le_app():
    """cc -> registro do ciclo mais recente + CPC do ciclo mais recente com CPC."""
    ref, cpc = {}, {}
    for ga in ORDEM_GA:
        d = json.load(open(os.path.join(DADOS, ga + '.json'), encoding='utf-8'))
        for c in d['cursos']:
            cc = c['cc']
            chave = (c['y'], ORDEM_GA.index(ga))
            if cc not in ref or chave > ref[cc][0]:
                ref[cc] = (chave, ga, c)
            # exige o CPC contínuo: nos ciclos sem CPC (`_partial`: 2025 e 2026) `pf` é a
            # faixa do ENADE. Até a v2.15.0 ela entrava como CPC e tomava o lugar do CPC
            # verdadeiro de um ciclo anterior
            if c.get('pc') is not None and c.get('pf') and (cc not in cpc or c['y'] > cpc[cc][0]):
                cpc[cc] = (c['y'], int(c['pf']), c.get('pc'))
    return ref, cpc


def chave_nome(nome):
    """Nome de curso sem acento, caixa nem espaço repetido."""
    s = unicodedata.normalize('NFD', str(nome).upper())
    return ' '.join(''.join(ch for ch in s if unicodedata.category(ch) != 'Mn').split())


def le_coorte(pasta, coorte, ano_ref):
    """Uma linha por curso: contagens ACUMULADAS até o fim (ano_ref), até o fim do
    1º ano e até o fim do prazo de integralização do curso.

    As colunas QT_* da planilha são do ano de referência (fluxo do ano), não
    acumuladas: QT_INGRESSANTE é o tamanho da turma e se repete; concluintes,
    desistentes e falecidos somam-se ano a ano, como o INEP faz para a TCA/TDA."""
    nome = 'indicadores_trajetoria_educacao_superior_%d_%d' % (coorte, ano_ref)
    cache = os.path.join(pasta, 'cache', nome + '.pkl')
    if os.path.exists(cache):
        print('  lendo', nome + '.pkl (cache) ...', flush=True)
        df = pd.read_pickle(cache)
    else:
        print('  lendo', nome + '.xlsx ...', flush=True)
        df = pd.read_excel(os.path.join(pasta, nome + '.xlsx'), header=8)
    df = df[df.CO_CURSO.notna()].copy()   # a última linha é a nota de rodapé da fonte
    assert (df.NU_ANO_INGRESSO == coorte).all() and df.NU_ANO_REFERENCIA.max() == ano_ref
    df['CO_CURSO'] = df.CO_CURSO.astype(int)
    df = df.sort_values(['CO_CURSO', 'NU_ANO_REFERENCIA'])
    g = df.groupby('CO_CURSO')
    for q in ('CONCLUINTE', 'DESISTENCIA', 'FALECIDO'):
        df[q + '_AC'] = g['QT_' + q].cumsum()
    fim = df[df.NU_ANO_REFERENCIA == ano_ref].set_index('CO_CURSO')
    ano1 = df[df.NU_ANO_REFERENCIA == df.NU_ANO_INGRESSO].set_index('CO_CURSO')
    prazo = df[df.NU_ANO_REFERENCIA == df.NU_ANO_INTEGRALIZACAO].set_index('CO_CURSO')
    for t in (fim, ano1, prazo):
        assert not t.index.duplicated().any(), 'curso repetido num mesmo ano'
    # conferência: as contagens acumuladas reproduzem as taxas publicadas pelo INEP
    difs = []
    for t in (fim, ano1, prazo):
        den = t.QT_INGRESSANTE - t.FALECIDO_AC
        ok = den > 0
        difs.append((100 * t.DESISTENCIA_AC[ok] / den[ok] - t.TDA[ok]).abs().max())
        difs.append((100 * t.CONCLUINTE_AC[ok] / den[ok] - t.TCA[ok]).abs().max())
    assert max(difs) < 1e-6, difs
    perm = fim.QT_INGRESSANTE - fim.CONCLUINTE_AC - fim.DESISTENCIA_AC - fim.FALECIDO_AC
    assert (perm == fim.QT_PERMANENCIA).all(), 'contagens não fecham com a permanência'
    print('    %d cursos, %d ingressantes; TDA/TCA (fim, 1º ano, prazo) = INEP (dif. máx. %.1e)'
          % (len(fim), fim.QT_INGRESSANTE.sum(), max(difs)))
    fim = fim.join(ano1[['CONCLUINTE_AC', 'DESISTENCIA_AC', 'FALECIDO_AC']], rsuffix='_1')
    fim = fim.join(prazo[['CONCLUINTE_AC', 'DESISTENCIA_AC', 'FALECIDO_AC']], rsuffix='_P')
    # concluintes que se formaram até a METADE do prazo (só cursos com prazo de 5 anos
    # ou mais), para a marca de formatura precoce da aba Menor evasão (v2.14.0)
    cedo = df[(df.NU_PRAZO_INTEGRALIZACAO >= 5) &
              (2 * (df.NU_ANO_REFERENCIA - df.NU_ANO_INGRESSO + 1) <= df.NU_PRAZO_INTEGRALIZACAO)]
    fim['CONC_CEDO'] = cedo.groupby('CO_CURSO').QT_CONCLUINTE.sum().reindex(fim.index).fillna(0)
    return fim


def le_censo(pasta, ano):
    """CO_CURSO -> ingressantes do curso no Censo daquele ano (QT_ING, soma dos polos)."""
    nome = 'MICRODADOS_CADASTRO_CURSOS_%d.CSV' % ano
    achados = glob.glob(os.path.join(pasta, '**', nome), recursive=True)
    if not achados:
        raise SystemExit('falta ' + nome + ' em ' + pasta + ' (zip em download.inep.gov.br/microdados/'
                         'microdados_censo_da_educacao_superior_%d.zip)' % ano)
    c = pd.read_csv(achados[0], sep=';', encoding='latin1', usecols=['CO_CURSO', 'QT_ING'], low_memory=False)
    return c.groupby('CO_CURSO').QT_ING.sum()


def entrada_indireta(tab, censo, ini, fim):
    """Cursos em que metade ou mais dos ingressantes das turmas ini..fim não consta como
    ingressante do curso no Censo do ano de entrada (v2.14.1).

    O INEP tira da trajetória os vínculos em Área Básica de Ingresso (ABI) e põe o aluno
    no curso de destino com a data de entrada original: quem saiu no ciclo comum não é
    contado em curso nenhum, e a TDA do destino fica subestimada. O mesmo vale para quem
    chegou por outro código. O excedente da turma sobre o QT_ING do Censo mede isso.
    Turma sem o curso no Censo não entra na conta; o curso só é marcado se as turmas
    comparáveis reunirem ao menos metade dos seus ingressantes."""
    p = []
    for a in range(ini, fim + 1):
        x = pd.DataFrame({'i': tab[a].QT_INGRESSANTE, 'c': censo[a].reindex(tab[a].index)})
        x['com'] = x.i.where(x.c.notna(), 0)
        x['exc'] = (x.i - x.c).clip(lower=0).fillna(0)
        p.append(x)
    s = pd.concat(p).groupby(level=0)[['i', 'com', 'exc']].sum()
    return set(s.index[(s.com > 0) & (2 * s.exc >= s.com) & (2 * s.com >= s.i)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--trajetoria', default=TRAJ_PADRAO)
    ap.add_argument('--censo', default=CENSO_PADRAO)
    a = ap.parse_args()

    print('MAPA-GR — evasão (Indicadores de Trajetória do INEP)')
    ref, cpc = le_app()
    print('  app: %d cursos (códigos e-MEC distintos)' % len(ref))
    tab = {c: le_coorte(a.trajetoria, c, r) for c, r in COORTES.items()}

    # uma grafia por nome de curso: a fonte mistura "LíNGUA" e "LÍNGUA", "SANITARIA" e
    # "SANITÁRIA", e o ranking por nome saía dividido em dois grupos (v2.16.1)
    conta = {}
    for c in tab:
        for nome, n in tab[c].NO_CURSO.astype(str).str.strip().str.upper().value_counts().items():
            conta.setdefault(chave_nome(nome), {}).setdefault(nome, 0)
            conta[chave_nome(nome)][nome] += n
    grafia = {k: max(v, key=lambda x: (sum(ord(ch) > 127 for ch in x), v[x])) for k, v in conta.items()}

    tabelas = {k: [] for k in ('ar', 'ie', 'ct', 'nome')}
    idx = {k: {} for k in tabelas}

    def ix(k, v):
        if v not in idx[k]:
            idx[k][v] = len(tabelas[k])
            tabelas[k].append(v)
        return idx[k][v]

    turmas = []
    for co, ano_ref in COORTES.items():
        df = tab[co]
        casa = df.index.isin(list(ref))
        turmas.append({
            'ano': co, 'ref': ano_ref, 'anos': ano_ref - co + 1,
            'cursos_inep': int(len(df)), 'cursos_no_app': int(casa.sum()),
            'ingressantes_inep': int(df.QT_INGRESSANTE.sum()),
            'ingressantes_no_app': int(df.QT_INGRESSANTE[casa].sum())})
    todos = sorted(set().union(*[set(tab[c].index) for c in COORTES]) & set(ref))
    linhas, k = [], {co: [] for co in COORTES}
    for cc in todos:
        _, ga, c = ref[cc]
        inep = None
        for co in COORTES:            # em ordem: nome/grau/modalidade da turma mais recente
            if cc in tab[co].index:
                r = tab[co].loc[cc]
                inep = r
                # o curso cujo prazo termina depois do fim do acompanhamento (ex.: prazo
                # de 10 anos na turma de 2017 acaba em 2026) não tem linha no fim do
                # prazo: as contagens do prazo ficam 0 e os ingressantes dele também saem
                # do denominador do prazo (último campo), senão a taxa no prazo cai (v2.12.2)
                tem_prazo = pd.notna(r['DESISTENCIA_AC_P'])
                k[co].append([int(r.QT_INGRESSANTE)] + [
                    int(r[q + suf]) if pd.notna(r[q + suf]) else 0
                    for suf in ('', '_1', '_P')
                    for q in ('CONCLUINTE_AC', 'DESISTENCIA_AC', 'FALECIDO_AC')]
                    + [int(r.QT_INGRESSANTE) if tem_prazo else 0])
            else:
                k[co].append(None)
        y_cpc, pf, pc = cpc.get(cc, (None, None, None))
        linhas.append([
            cc, ORDEM_GA.index(ga), ix('ar', c['ar']), c.get('sg') or '',
            ix('ie', c.get('ie') or ''), ix('ct', c.get('ct') or ''), c.get('u') or '',
            ix('nome', grafia[chave_nome(inep.NO_CURSO)]),
            int(inep.TP_GRAU_ACADEMICO) if pd.notna(inep.TP_GRAU_ACADEMICO) else 0,
            int(inep.TP_MODALIDADE_ENSINO) if pd.notna(inep.TP_MODALIDADE_ENSINO) else 0,
            pf, y_cpc, pc])

    # números das ressalvas de cada turma (v2.13.0), sobre os cursos do app: quantos
    # ainda estão matriculados no fim do acompanhamento e quantos ingressantes ficam
    # fora da taxa no prazo (prazo do curso termina depois do fim do acompanhamento)
    for t in turmas:
        v = [sum(x[i] for x in k[t['ano']] if x) for i in range(11)]
        t['perm_fim'] = round((v[0] - v[1] - v[2] - v[3]) / v[0], 4)
        t['fora_prazo'] = round(1 - v[10] / v[0], 4)

    # formatura precoce (v2.14.0): nas turmas de 2010 a 2017 somadas, mais da metade dos
    # concluintes (30 ou mais) se formou até a metade do prazo. É o padrão dos cursos de
    # segundo ciclo, em que o aluno entra já com um bacharelado interdisciplinar
    cedo = []
    for cc in todos:
        rs = [tab[co].loc[cc] for co in range(2010, 2018) if cc in tab[co].index]
        conc = sum(r.CONCLUINTE_AC for r in rs)
        if conc >= 30 and 2 * sum(r.CONC_CEDO for r in rs) > conc:
            cedo.append(cc)
    print('  formatura precoce: %d cursos' % len(cedo))

    censo = {a_: le_censo(a.censo, a_) for a_ in range(min(r[0] for r in RECORTES_MENOR),
                                                       max(r[1] for r in RECORTES_MENOR) + 1)}
    indireta = {}
    for ini, fim in RECORTES_MENOR:
        s = entrada_indireta(tab, censo, ini, fim)
        indireta['%d-%d' % (ini, fim)] = [cc for cc in todos if cc in s]
        print('  entrada indireta %d-%d: %d cursos' % (ini, fim, len(indireta['%d-%d' % (ini, fim)])))

    gerado = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    saida = {
        'versao': VERSAO,
        'gerado_em': gerado,
        'fonte': 'INEP — Indicadores de Trajetória da Educação Superior',
        'fonte_url': FONTE_URL,
        # turmas: ano de ingresso, último ano acompanhado, anos de acompanhamento e
        # cobertura (cursos e ingressantes do INEP que o app casa pelo código e-MEC)
        'turmas': turmas,
        'campos': ['cc', 'ga', 'ar', 'sg', 'ie', 'ct', 'uf', 'nome', 'grau', 'mod',
                   'cpc_faixa', 'cpc_ano', 'cpc'],
        # contagens por turma (arquivos evasao_<turma>.json): ingressantes e,
        # ACUMULADOS, concluintes/desistentes/falecidos no fim do acompanhamento, no
        # fim do 1º ano e no fim do prazo do curso
        'contagens': ['ingressantes', 'concluintes', 'desistentes', 'falecidos',
                      'concluintes_1ano', 'desistentes_1ano', 'falecidos_1ano',
                      'concluintes_prazo', 'desistentes_prazo', 'falecidos_prazo',
                      'ingressantes_prazo'],   # 0 se o prazo do curso termina depois do fim
        'grau': {'1': 'Bacharelado', '2': 'Licenciatura', '3': 'Tecnológico'},
        'mod': {'1': 'Presencial', '2': 'A distância'},
        'ga': ORDEM_GA,
        'ar': tabelas['ar'], 'ie': tabelas['ie'], 'ct': tabelas['ct'], 'nome': tabelas['nome'],
        'cedo': cedo,        # códigos e-MEC com formatura precoce (aba Menor evasão)
        'indireta': indireta,   # por opção de turmas da aba: cursos com entrada indireta
        'cursos': linhas,
    }
    destino = os.path.join(DADOS, 'evasao.json')
    with open(destino, 'w', encoding='utf-8') as f:
        json.dump(saida, f, ensure_ascii=False, separators=(',', ':'))
    print('  %d cursos do app com trajetória → %s (%.0f KB)'
          % (len(linhas), os.path.relpath(destino, BASE), os.path.getsize(destino) / 1024))
    for t in turmas:
        arq = os.path.join(DADOS, 'evasao_%d.json' % t['ano'])
        with open(arq, 'w', encoding='utf-8') as f:
            json.dump({'versao': VERSAO, 'gerado_em': gerado, 'ano': t['ano'], 'ref': t['ref'],
                       'k': k[t['ano']]}, f, separators=(',', ':'))
        print('  turma %d (até %d): %d de %d cursos do INEP no app; %.1f %% dos ingressantes → %s (%.0f KB)'
              % (t['ano'], t['ref'], t['cursos_no_app'], t['cursos_inep'],
                 100 * t['ingressantes_no_app'] / t['ingressantes_inep'],
                 os.path.basename(arq), os.path.getsize(arq) / 1024))


if __name__ == '__main__':
    main()
