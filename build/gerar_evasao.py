#!/usr/bin/env python3
"""
MAPA-GR v2.12 — evasão por curso (Indicadores de Trajetória do INEP).

Lê as planilhas dos "Indicadores de Trajetória da Educação Superior" (uma por
turma de ingresso: 2016 e 2017, ambas acompanhadas até 2025) e grava
docs/dados/evasao.json, autocontido, com UMA linha por curso do app (código
e-MEC `cc` = CO_CURSO do INEP).

    python3 build/gerar_evasao.py                       # planilhas no lugar de sempre
    python3 build/gerar_evasao.py --trajetoria <pasta>  # outra pasta com os .xlsx

Fonte: gov.br/inep → Dados abertos → Indicadores educacionais →
Indicadores de Trajetória da Educação Superior
(download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/
indicadores_trajetoria_es_2016-2025.zip e ..._2017-2025.zip).

O QUE SAI DE CADA FONTE
- Do INEP (planilha de trajetória), na linha do ÚLTIMO ano de referência (2025):
  ingressantes e, somados ano a ano, concluintes, desistentes e falecidos (até 2025,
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
from datetime import datetime

import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, 'docs', 'dados')
TRAJ_PADRAO = os.path.join(BASE, '..', 'indicadores_fluxo_inep', 'trajetoria')
COORTES = (2016, 2017)
ANO_REF = 2025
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
            if c.get('pf') not in (None, '') and (cc not in cpc or c['y'] > cpc[cc][0]):
                cpc[cc] = (c['y'], int(c['pf']), c.get('pc'))
    return ref, cpc


def le_coorte(pasta, coorte):
    """Uma linha por curso: contagens ACUMULADAS até o fim (2025), até o fim do
    1º ano e até o fim do prazo de integralização do curso.

    As colunas QT_* da planilha são do ano de referência (fluxo do ano), não
    acumuladas: QT_INGRESSANTE é o tamanho da turma e se repete; concluintes,
    desistentes e falecidos somam-se ano a ano, como o INEP faz para a TCA/TDA."""
    arq = os.path.join(pasta, 'indicadores_trajetoria_educacao_superior_%d_%d.xlsx' % (coorte, ANO_REF))
    print('  lendo', os.path.basename(arq), '...', flush=True)
    df = pd.read_excel(arq, header=8)
    df = df[df.CO_CURSO.notna()].copy()   # a última linha é a nota de rodapé da fonte
    df['CO_CURSO'] = df.CO_CURSO.astype(int)
    df = df.sort_values(['CO_CURSO', 'NU_ANO_REFERENCIA'])
    g = df.groupby('CO_CURSO')
    for q in ('CONCLUINTE', 'DESISTENCIA', 'FALECIDO'):
        df[q + '_AC'] = g['QT_' + q].cumsum()
    fim = df[df.NU_ANO_REFERENCIA == ANO_REF].set_index('CO_CURSO')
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
    return fim


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--trajetoria', default=TRAJ_PADRAO)
    a = ap.parse_args()

    print('MAPA-GR — evasão (Indicadores de Trajetória do INEP)')
    ref, cpc = le_app()
    print('  app: %d cursos (códigos e-MEC distintos)' % len(ref))
    tab = {c: le_coorte(a.trajetoria, c) for c in COORTES}

    tabelas = {k: [] for k in ('ar', 'ie', 'ct', 'nome')}
    idx = {k: {} for k in tabelas}

    def ix(k, v):
        if v not in idx[k]:
            idx[k][v] = len(tabelas[k])
            tabelas[k].append(v)
        return idx[k][v]

    linhas, cobertura = [], {}
    for co in COORTES:
        df = tab[co]
        casa = df.index.isin(list(ref))
        cobertura[str(co)] = {
            'cursos_inep': int(len(df)), 'cursos_no_app': int(casa.sum()),
            'ingressantes_inep': int(df.QT_INGRESSANTE.sum()),
            'ingressantes_no_app': int(df.QT_INGRESSANTE[casa].sum())}
    todos = sorted(set().union(*[set(tab[c].index) for c in COORTES]) & set(ref))
    for cc in todos:
        _, ga, c = ref[cc]
        conts, inep = [], None
        for co in COORTES:
            if cc in tab[co].index:
                r = tab[co].loc[cc]
                inep = r
                # o curso cujo prazo termina depois de ANO_REF (prazo de 10 anos na
                # turma de 2017 acaba em 2026) não tem linha no fim do prazo: as
                # contagens do prazo ficam 0 e os ingressantes dele também saem do
                # denominador do prazo (último campo), senão a taxa no prazo cai (v2.12.2)
                tem_prazo = pd.notna(r['DESISTENCIA_AC_P'])
                conts.append([int(r.QT_INGRESSANTE)] + [
                    int(r[q + suf]) if pd.notna(r[q + suf]) else 0
                    for suf in ('', '_1', '_P')
                    for q in ('CONCLUINTE_AC', 'DESISTENCIA_AC', 'FALECIDO_AC')]
                    + [int(r.QT_INGRESSANTE) if tem_prazo else 0])
            else:
                conts.append(None)
        y_cpc, pf, pc = cpc.get(cc, (None, None, None))
        linhas.append([
            cc, ORDEM_GA.index(ga), ix('ar', c['ar']), c.get('sg') or '',
            ix('ie', c.get('ie') or ''), ix('ct', c.get('ct') or ''), c.get('u') or '',
            ix('nome', str(inep.NO_CURSO).strip()),
            int(inep.TP_GRAU_ACADEMICO) if pd.notna(inep.TP_GRAU_ACADEMICO) else 0,
            int(inep.TP_MODALIDADE_ENSINO) if pd.notna(inep.TP_MODALIDADE_ENSINO) else 0,
            pf, y_cpc, pc, conts[0], conts[1]])

    saida = {
        'versao': '2.12.2',
        'gerado_em': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'fonte': 'INEP — Indicadores de Trajetória da Educação Superior',
        'fonte_url': FONTE_URL,
        'coortes': list(COORTES), 'ano_ref': ANO_REF,
        'cobertura': cobertura,
        'campos': ['cc', 'ga', 'ar', 'sg', 'ie', 'ct', 'uf', 'nome', 'grau', 'mod',
                   'cpc_faixa', 'cpc_ano', 'cpc', 'k2016', 'k2017'],
        # contagens por turma: ingressantes e, ACUMULADOS, concluintes/desistentes/
        # falecidos no fim (2025), no fim do 1º ano e no fim do prazo do curso
        'contagens': ['ingressantes', 'concluintes', 'desistentes', 'falecidos',
                      'concluintes_1ano', 'desistentes_1ano', 'falecidos_1ano',
                      'concluintes_prazo', 'desistentes_prazo', 'falecidos_prazo',
                      'ingressantes_prazo'],   # 0 se o prazo do curso termina depois de ano_ref
        'grau': {'1': 'Bacharelado', '2': 'Licenciatura', '3': 'Tecnológico'},
        'mod': {'1': 'Presencial', '2': 'A distância'},
        'ga': ORDEM_GA,
        'ar': tabelas['ar'], 'ie': tabelas['ie'], 'ct': tabelas['ct'], 'nome': tabelas['nome'],
        'cursos': linhas,
    }
    destino = os.path.join(DADOS, 'evasao.json')
    with open(destino, 'w', encoding='utf-8') as f:
        json.dump(saida, f, ensure_ascii=False, separators=(',', ':'))
    print('  %d cursos do app com trajetória → %s (%.0f KB)'
          % (len(linhas), os.path.relpath(destino, BASE), os.path.getsize(destino) / 1024))
    for co, v in cobertura.items():
        print('  turma %s: %d de %d cursos do INEP no app; %.1f %% dos ingressantes'
              % (co, v['cursos_no_app'], v['cursos_inep'],
                 100 * v['ingressantes_no_app'] / v['ingressantes_inep']))


if __name__ == '__main__':
    main()
