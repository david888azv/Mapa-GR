#!/usr/bin/env python3
"""
MAPA-GR v2.0 — Gerador de dataset consolidado por grande área.

Lê todos os arquivos CPC/ENADE/IDD da pasta dados_inep/ e produz 10 arquivos JSON
em docs/dados/ e dados/ (raiz), um por grande área CAPES/CNPq + metadata.json.

Fontes:
  - CPC_2017.xlsx (Licenciaturas pré-COVID + Eng)
  - CPC_2021.xlsx (Licenciaturas pós-COVID)
  - CPC_2022.xlsx (Sociais Aplicadas)
  - CPC_2023.xlsx (Saúde/Eng/Agro)
  - conceito_enade_2018.xlsx + IDD_2018.xlsx + CPC_2018.xlsx (Sociais Aplicadas 2018;
    no INEP, o último se chama portal_CPC_edicao2018.xlsx)
  - CPC_2019.xlsx (Engenharias, Saúde, Agrárias e tecnólogos, 2019)
  - conceito_enade_licenciaturas_2025.xlsx, conceito_enade_medicina_2025.xlsx e
    conceito_enamed_2026.xlsx (parciais, modelo novo: % de concluintes >= padrão)
  - conceito_enade_bacharelados_e_tecnologos_2025.xlsx (parcial, nota contínua)

Saída: docs/dados/{grande_area}.json (minificado)
"""

import openpyxl
import glob
import json
import os
import re
import unicodedata
from collections import defaultdict
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
IN_DIR = os.path.join(BASE, 'dados_inep')
CC_NOME_PATH = os.path.join(IN_DIR, 'cc_nome.json')


def _norm_nome(x):
    """Chave de comparacao: sem acento, sem parenteses (BACHARELADO/...), so alnum."""
    x = re.sub(r'\(.*?\)', '', x or '')
    x = unicodedata.normalize('NFKD', x).encode('ascii', 'ignore').decode()
    return re.sub(r'[^A-Za-z0-9]', '', x).upper()


def carregar_cc_nome():
    """Mapa cc(str) -> nome real do curso (Censo). Vazio se ausente (nao fatal)."""
    if not os.path.exists(CC_NOME_PATH):
        print(f'  [aviso] {CC_NOME_PATH} ausente — rode gerar_cc_nome.py antes '
              'para preencher os nomes reais (campo `nc`). Seguindo sem eles.')
        return {}
    with open(CC_NOME_PATH, encoding='utf-8') as f:
        return json.load(f)


def injetar_nomes(cursos, cc_nome):
    """Preenche `nc` (nome real do curso) SO quando ele acrescenta informacao alem
    da area de avaliacao ENADE (`ar`) — i.e., nos cursos agrupados em areas
    genericas como "ENGENHARIA". Retorna (n_preenchidos, n_resolvidos)."""
    n_fill = n_res = 0
    for c in cursos:
        nome = cc_nome.get(str(c.get('cc')))
        if not nome:
            continue
        n_res += 1
        if _norm_nome(nome) != _norm_nome(c.get('ar', '')):
            c['nc'] = nome
            n_fill += 1
    return n_fill, n_res

# ===== Mapeamento Área INEP → Grande Área =====
AREA_TO_GROUP = {
    # Exatas e da Terra
    'FÍSICA (LICENCIATURA)': 'exatas',
    'FÍSICA (BACHARELADO)': 'exatas',
    'MATEMÁTICA (LICENCIATURA)': 'exatas',
    'MATEMÁTICA (BACHARELADO)': 'exatas',
    'QUÍMICA (LICENCIATURA)': 'exatas',
    'QUÍMICA (BACHARELADO)': 'exatas',
    'CIÊNCIA DA COMPUTAÇÃO (BACHARELADO)': 'exatas',
    'CIÊNCIA DA COMPUTAÇÃO (LICENCIATURA)': 'exatas',
    'SISTEMAS DE INFORMAÇÃO': 'exatas',
    # Biológicas
    'CIÊNCIAS BIOLÓGICAS (LICENCIATURA)': 'biologicas',
    'CIÊNCIAS BIOLÓGICAS (BACHARELADO)': 'biologicas',
    'BIOMEDICINA': 'biologicas',
    # Engenharias
    'ENGENHARIA': 'engenharias',
    'ENGENHARIA AMBIENTAL': 'engenharias',
    'ENGENHARIA CIVIL': 'engenharias',
    'ENGENHARIA DA COMPUTAÇÃO': 'engenharias',
    'ENGENHARIA DE ALIMENTOS': 'engenharias',
    'ENGENHARIA DE COMPUTAÇÃO I': 'engenharias',
    'ENGENHARIA DE CONTROLE E AUTOMAÇÃO': 'engenharias',
    'ENGENHARIA DE PRODUÇÃO': 'engenharias',
    'ENGENHARIA ELÉTRICA': 'engenharias',
    'ENGENHARIA FLORESTAL': 'engenharias',
    'ENGENHARIA MECÂNICA': 'engenharias',
    'ENGENHARIA QUÍMICA': 'engenharias',
    'ARQUITETURA E URBANISMO': 'engenharias',
    # Saúde
    'ENFERMAGEM': 'saude',
    'FARMÁCIA': 'saude',
    'FISIOTERAPIA': 'saude',
    'FONOAUDIOLOGIA': 'saude',
    'MEDICINA': 'saude',
    'NUTRIÇÃO': 'saude',
    'ODONTOLOGIA': 'saude',
    'PSICOLOGIA': 'saude',
    'EDUCAÇÃO FÍSICA (LICENCIATURA)': 'saude',
    'EDUCAÇÃO FÍSICA (BACHARELADO)': 'saude',
    # Agrárias
    'AGRONOMIA': 'agrarias',
    'ZOOTECNIA': 'agrarias',
    'MEDICINA VETERINÁRIA': 'agrarias',
    # Sociais Aplicadas
    'ADMINISTRAÇÃO': 'sociais',
    'ADMINISTRAÇÃO PÚBLICA': 'sociais',
    'DIREITO': 'sociais',
    'CIÊNCIAS CONTÁBEIS': 'sociais',
    'CIÊNCIAS ECONÔMICAS': 'sociais',
    'COMUNICAÇÃO SOCIAL - JORNALISMO': 'sociais',
    'JORNALISMO': 'sociais',
    'COMUNICAÇÃO SOCIAL - PUBLICIDADE E PROPAGANDA': 'sociais',
    'PUBLICIDADE E PROPAGANDA': 'sociais',
    'SERVIÇO SOCIAL': 'sociais',
    'RELAÇÕES INTERNACIONAIS': 'sociais',
    'TURISMO': 'sociais',
    'DESIGN': 'sociais',
    'SECRETARIADO EXECUTIVO': 'sociais',
    # Humanas
    'PEDAGOGIA (LICENCIATURA)': 'humanas',
    'HISTÓRIA (LICENCIATURA)': 'humanas',
    'HISTÓRIA (BACHARELADO)': 'humanas',
    'GEOGRAFIA (LICENCIATURA)': 'humanas',
    'GEOGRAFIA (BACHARELADO)': 'humanas',
    'FILOSOFIA (LICENCIATURA)': 'humanas',
    'FILOSOFIA (BACHARELADO)': 'humanas',
    'CIÊNCIAS SOCIAIS (LICENCIATURA)': 'humanas',
    'CIÊNCIAS SOCIAIS (BACHARELADO)': 'humanas',
    'TEOLOGIA': 'humanas',
    # Letras e Artes
    'LETRAS-PORTUGUÊS (LICENCIATURA)': 'letras',
    'LETRAS-PORTUGUÊS (BACHARELADO)': 'letras',
    'LETRAS-PORTUGUÊS E ESPANHOL (LICENCIATURA)': 'letras',
    'LETRAS-PORTUGUÊS E INGLÊS (LICENCIATURA)': 'letras',
    'Letras - Inglês': 'letras',
    'MÚSICA (LICENCIATURA)': 'letras',
    'ARTES VISUAIS (LICENCIATURA)': 'letras',
}

GROUP_LABELS = {
    'exatas': 'Ciências Exatas e da Terra',
    'biologicas': 'Ciências Biológicas',
    'engenharias': 'Engenharias',
    'saude': 'Ciências da Saúde',
    'agrarias': 'Ciências Agrárias',
    'sociais': 'Ciências Sociais Aplicadas',
    'humanas': 'Ciências Humanas',
    'letras': 'Linguística, Letras e Artes',
    'tecnologos': 'Cursos Tecnólogos',
}

GROUP_ICONS = {
    'exatas': '🔬', 'biologicas': '🌿', 'engenharias': '⚙️',
    'saude': '⚕️', 'agrarias': '🌾', 'sociais': '💼',
    'humanas': '📚', 'letras': '🎨', 'tecnologos': '🛠️',
}

GROUP_ORDER = ['exatas', 'biologicas', 'engenharias', 'saude', 'agrarias',
               'sociais', 'humanas', 'letras', 'tecnologos']


def group_of(area):
    if area in AREA_TO_GROUP:
        return AREA_TO_GROUP[area]
    if 'TECNOLOGIA EM' in area.upper() or 'TECNOLÓGICO' in area.upper():
        return 'tecnologos'
    return None


def fnum(v):
    # Sem arredondar (v2.11.8): o valor exato do INEP vai para o JSON e o app arredonda
    # UMA vez, ao exibir (função arred). Guardar 3 casas e exibir 2 era arredondamento
    # duplo: o Enade 2,1747 virava 2,175 e aparecia como 2,18.
    if v is None or v in ('', '-', 'SC', 'NS'):
        return None
    try:
        return float(str(v).replace(",", "."))
    except Exception:
        return None


def iint(v):
    if v is None or v == '':
        return None
    try:
        return int(float(str(v).replace(',', '.')))
    except Exception:
        return None


def s(v):
    return '' if v is None else str(v).strip()


def clean(d):
    return {k: v for k, v in d.items() if v not in (None, '')}


# ===== Município: normalização da grafia =====
#
# A planilha do ENADE 2018 (única fonte do ciclo de 2018) grava o município em
# CAIXA ALTA e sem acento — "SAO ROQUE" onde todos os outros ciclos gravam
# "São Roque". Sem correção, o mesmo município vira DUAS entradas nos filtros do
# app e quem filtra por "São Paulo" perde o ciclo de 2018 inteiro.
#
# A correção não adivinha acento: usa o Código do Município (IBGE), que existe em
# todas as planilhas do INEP, para buscar a grafia correta nos ciclos que a têm.

CONECTIVOS_PT = {'da', 'das', 'de', 'do', 'dos', 'e'}

# Municípios que só aparecem no ciclo de 2018 — não há grafia acentuada em
# nenhuma planilha do INEP para copiar. Chave = Código do Município (IBGE).
# Se `normalizar_municipios` reportar código fora desta tabela, acrescente-o.
MUNICIPIOS_SO_EM_2018 = {
    '2312403': 'São Gonçalo do Amarante',
    '2412500': 'São Miguel',
    '3139607': 'Mantena',
    '3152006': 'Pompéu',
    '3202306': 'Guaçuí',
    '3302502': 'Magé',
    '5100201': 'Água Boa',
    '4103453': 'Cafelândia',
    '4120002': 'Porecatu',
    '4125605': 'São Mateus do Sul',
    '4300604': 'Alvorada',
    '4313201': 'Nova Petrópolis',
    '4313391': 'Novo Cabrais',
}


def _bem_grafado(x):
    """Um nome bem grafado tem minúscula; o de 2018 é todo em caixa alta.

    Testar por ausência de acento não serve: `SANTA BARBARA D´OESTE` traz o
    acento agudo solto (U+00B4), que não é letra acentuada e passaria por
    grafia correta.
    """
    return any(ch.islower() for ch in x)


def _grafia_degradada(x):
    """True quando o nome está em caixa alta (o defeito de 2018)."""
    return bool(x) and not _bem_grafado(x)


def _titulo_pt(nome):
    """Último recurso: capitaliza mantendo os conectivos em minúscula.

    Não recupera acento — serve só para o município novo que ainda não esteja em
    MUNICIPIOS_SO_EM_2018, e o log avisa quando isso acontece.
    """
    palavras = nome.lower().split()
    return ' '.join(p if i and p in CONECTIVOS_PT else p.capitalize()
                    for i, p in enumerate(palavras))


def municipios_canonicos(in_dir):
    """Mapa código IBGE -> nome do município, colhido das planilhas bem grafadas.

    Varre toda a pasta em vez de listar arquivos: qualquer planilha do INEP com
    as colunas "Código do Município" e "Município ..." serve de fonte, e novas
    planilhas passam a contribuir sozinhas. Nomes em caixa alta são ignorados,
    senão o próprio 2018 (e as poucas planilhas que gravam `MAGÉ`) se
    autoconfirmariam.
    """
    por_codigo = {}
    for caminho in sorted(glob.glob(os.path.join(in_dir, '*.xlsx'))):
        wb = openpyxl.load_workbook(caminho, read_only=True, data_only=True)
        for aba in wb.sheetnames:
            linhas = wb[aba].iter_rows(values_only=True)
            try:
                cab = [s(x) for x in next(linhas)]
            except StopIteration:
                continue
            i_cod = next((j for j, h in enumerate(cab)
                          if 'Código do Município' in h), None)
            i_nome = next((j for j, h in enumerate(cab)
                           if h.startswith('Município')), None)
            if i_cod is None or i_nome is None:
                continue
            for r in linhas:
                if not r:
                    continue
                cod, nome = s(r[i_cod]), s(r[i_nome])
                if cod and nome and _bem_grafado(nome):
                    por_codigo.setdefault(cod, nome)
        wb.close()
    return por_codigo


def normalizar_municipios(cursos, in_dir):
    """Corrige `mu` onde a grafia veio degradada, pelo Código do Município.

    Consome o campo temporário `_cm` gravado pelos extratores. Devolve
    (corrigidos, por_tabela, residuais) — `residuais` são os municípios que
    caíram no _titulo_pt, isto é, seguem sem acento.
    """
    alvos = [c for c in cursos if _grafia_degradada(c.get('mu', ''))]
    if not alvos:
        for c in cursos:
            c.pop('_cm', None)
        return 0, 0, []

    canon = municipios_canonicos(in_dir)
    corrigidos = por_tabela = 0
    residuais = set()
    for c in cursos:
        cod = c.pop('_cm', '')
        mu = c.get('mu', '')
        if not mu or not _grafia_degradada(mu):
            continue
        nome = canon.get(cod)
        if nome is None:
            nome = MUNICIPIOS_SO_EM_2018.get(cod)
            if nome is not None:
                por_tabela += 1
            else:
                nome = _titulo_pt(mu)
                residuais.add(f'{cod or "sem código"} {mu}/{c.get("u", "")}')
        c['mu'] = nome
        corrigidos += 1
    return corrigidos, por_tabela, sorted(residuais)


# ===== Extraction functions =====

def extract_cpc_2017(path):
    """CPC 2017: Licenciaturas + alguns Bacharelados + Engenharias pré-COVID."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb['PORTAL_CPC_2017']
    out = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or not r or not r[0]:
            continue
        area = s(r[2])
        grau = ('Bacharelado' if '(BACHARELADO)' in area.upper()
                else 'Licenciatura' if '(LICENCIATURA)' in area.upper() else 'Outro')
        d = {
            'y': 2017, 'ar': area, 'g': grau, 'ci': iint(r[3]), 'ie': s(r[4]), 'sg': s(r[5]),
            'o': s(r[6]), 'ct': s(r[7]), 'cc': iint(r[8]), 'm': s(r[9]), 'mu': s(r[11]), 'u': s(r[12]),
            'ni': iint(r[13]), 'np': iint(r[14]), 'fg': fnum(r[15]), 'ce': fnum(r[16]),
            'e': fnum(r[17]), 'ib': fnum(r[20]), 'ip': fnum(r[21]), 'op': fnum(r[23]),
            'nf': fnum(r[25]), 'of': fnum(r[27]), 'nd': iint(r[28]),
            'ms': fnum(r[30]), 'dr': fnum(r[32]), 'rg': fnum(r[34]),
            'pc': fnum(r[35]), 'pf': iint(r[36]),
        }
        out.append(clean(d))
    return out


def extract_cpc_2019(path):
    """CPC 2019: Engenharias, Saúde, Agrárias e parte dos tecnólogos (desde a v2.16.0)."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb['CPC2019']
    out = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0:
            if (s(r[8]), s(r[36]), s(r[37])) != ('Código do Curso', 'CPC (Contínuo)', 'CPC (Faixa)'):
                raise SystemExit(f'{path}: leiaute inesperado')
            continue
        if not r or not r[0]:
            continue
        if iint(r[0]) != 2019:
            raise SystemExit(f'{path}: linha {i + 1} é do ano {r[0]}, não de 2019')
        d = {
            'y': 2019, 'ar': s(r[2]), 'ci': iint(r[3]), 'ie': s(r[4]), 'sg': s(r[5]),
            'o': s(r[6]), 'ct': s(r[7]), 'cc': iint(r[8]), 'm': s(r[9]), 'mu': s(r[11]), 'u': s(r[12]),
            'ni': iint(r[13]), 'np': iint(r[14]), 'fg': fnum(r[15]), 'ce': fnum(r[17]),
            'e': fnum(r[19]), 'ib': fnum(r[22]), 'ip': fnum(r[23]), 'op': fnum(r[25]),
            'nf': fnum(r[27]), 'of': fnum(r[29]),
            'ms': fnum(r[31]), 'dr': fnum(r[33]), 'rg': fnum(r[35]),
            'pc': fnum(r[36]), 'pf': iint(r[37]),
        }
        out.append(clean(d))
    return out


def extract_cpc_2021(path):
    """CPC 2021: Licenciaturas pós-COVID."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb['CPC2021']
    out = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or not r or not r[0]:
            continue
        d = {
            'y': 2021, 'ar': s(r[2]), 'g': s(r[3]), 'ci': iint(r[4]), 'ie': s(r[5]), 'sg': s(r[6]),
            'o': s(r[7]), 'ct': s(r[8]), 'cc': iint(r[9]), 'm': s(r[10]), 'mu': s(r[12]), 'u': s(r[13]),
            'ni': iint(r[14]), 'np': iint(r[15]), 'fg': fnum(r[16]), 'ce': fnum(r[18]),
            'e': fnum(r[20]), 'ib': fnum(r[23]), 'ip': fnum(r[24]), 'op': fnum(r[26]),
            'nf': fnum(r[28]), 'of': fnum(r[30]),
            'ms': fnum(r[32]), 'dr': fnum(r[34]), 'rg': fnum(r[36]),
            'pc': fnum(r[37]), 'pf': iint(r[38]),
        }
        out.append(clean(d))
    return out


def extract_cpc_2022(path):
    """CPC 2022: Sociais Aplicadas pós-COVID."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb['CPC 2022']
    out = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or not r or not r[0]:
            continue
        d = {
            'y': 2022, 'ar': s(r[8]), 'ci': iint(r[1]), 'ie': s(r[2]), 'sg': s(r[3]),
            'o': s(r[4]), 'ct': s(r[5]), 'cc': iint(r[6]), 'm': s(r[9]), 'mu': s(r[11]), 'u': s(r[12]),
            'ni': iint(r[13]), 'np': iint(r[14]), 'fg': fnum(r[15]), 'ce': fnum(r[17]),
            'e': fnum(r[19]), 'ib': fnum(r[22]), 'ip': fnum(r[23]), 'op': fnum(r[25]),
            'nf': fnum(r[27]), 'of': fnum(r[29]),
            'ms': fnum(r[31]), 'dr': fnum(r[33]), 'rg': fnum(r[35]),
            'pc': fnum(r[36]), 'pf': iint(r[37]),
        }
        out.append(clean(d))
    return out


def extract_cpc_2023(path):
    """CPC 2023: Saúde + Engenharias pós-COVID."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb['CPC_2023']
    out = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or not r or not r[0]:
            continue
        d = {
            'y': 2023, 'ar': s(r[8]), 'ci': iint(r[1]), 'ie': s(r[2]), 'sg': s(r[3]),
            'o': s(r[4]), 'ct': s(r[5]), 'cc': iint(r[6]), 'm': s(r[9]), 'mu': s(r[11]), 'u': s(r[12]),
            'ni': iint(r[13]), 'np': iint(r[14]), 'fg': fnum(r[15]), 'ce': fnum(r[17]),
            'e': fnum(r[19]), 'ib': fnum(r[22]), 'ip': fnum(r[23]), 'op': fnum(r[25]),
            'nf': fnum(r[27]), 'of': fnum(r[29]),
            'ms': fnum(r[31]), 'dr': fnum(r[33]), 'rg': fnum(r[35]),
            'pc': fnum(r[36]), 'pf': iint(r[37]),
        }
        out.append(clean(d))
    return out


def extract_2018(enade_path, idd_path, cpc_path):
    """2018: três planilhas do INEP, cada uma como fonte só do que é dela.

    Até a v2.15.0 este ciclo entrava sem CPC, sob a afirmação de que o INEP não o
    publicara. Publicou (portal_CPC_edicao2018.xlsx, na aba 2018 dos Indicadores de
    Qualidade; atualizado em 19/12/2019). O cadastro do curso, o Enade e o IDD
    continuam vindo das planilhas próprias porque a do CPC 2018 grava AUSÊNCIA como
    zero (111 IDD, 155 notas do Enade, 956 siglas "0") e traz 294 municípios
    divergentes, com código IBGE 0 ou trocado. Dela saem só o CPC e os componentes
    que não existem em outro lugar."""
    wb_e = openpyxl.load_workbook(enade_path, read_only=True, data_only=True)
    ws_e = wb_e['Conceito_Enade_2018']
    cursos = {}
    for i, r in enumerate(ws_e.iter_rows(values_only=True)):
        if i == 0 or not r:
            continue
        cc = iint(r[8])
        if cc is None:
            continue
        cursos[cc] = {
            'y': 2018, 'ar': s(r[2]), 'ci': iint(r[3]), 'ie': s(r[4]), 'sg': s(r[5]),
            'o': s(r[6]), 'ct': s(r[7]), 'cc': cc, 'm': s(r[9]), 'mu': s(r[11]), 'u': s(r[12]),
            'ni': iint(r[13]), 'np': iint(r[14]), 'fg': fnum(r[15]), 'ce': fnum(r[17]),
            'e': fnum(r[19]),
            '_cm': s(r[10]),  # Código do Município: só para normalizar `mu`, some depois
        }
    wb_i = openpyxl.load_workbook(idd_path, read_only=True, data_only=True)
    ws_i = wb_i['IDD_2018']
    for i, r in enumerate(ws_i.iter_rows(values_only=True)):
        if i == 0 or not r:
            continue
        cc = iint(r[8])
        if cc is None or cc not in cursos:
            continue
        cursos[cc]['ib'] = fnum(r[17])
        cursos[cc]['ip'] = fnum(r[18])
    ws_c = openpyxl.load_workbook(cpc_path, read_only=True, data_only=True)['CPC']
    vistos = set()
    for i, r in enumerate(ws_c.iter_rows(values_only=True)):
        if i == 0:
            if (s(r[0]), s(r[36]), s(r[37])) != ('Ano', 'CPC (Contínuo)', 'CPC (Faixa)'):
                raise SystemExit(f'{cpc_path}: leiaute inesperado')
            continue
        if not r or not r[0]:
            continue
        if iint(r[0]) != 2018:   # a pasta já teve este arquivo com nome de CPC 2017
            raise SystemExit(f'{cpc_path}: linha {i + 1} é do ano {r[0]}, não de 2018')
        cc = iint(r[6])
        if cc not in cursos or cc in vistos:
            raise SystemExit(f'{cpc_path}: curso {cc} repetido ou ausente do Enade 2018')
        vistos.add(cc)
        c = cursos[cc]
        c['pc'], c['pf'] = fnum(r[36]), iint(r[37])
        # questionário do estudante (escala 1-6) e docentes: sem nota bruta não há nota
        # padronizada; nos três primeiros, bruta 0 é ausência (0 não existe na escala)
        for k, j in (('op', 24), ('nf', 26), ('of', 28)):
            c[k] = fnum(r[j + 1]) if fnum(r[j]) else None
        for k, j in (('ms', 30), ('dr', 32), ('rg', 34)):
            c[k] = fnum(r[j + 1]) if fnum(r[j]) is not None else None
    if len(vistos) != len(cursos):
        raise SystemExit(f'{cpc_path}: {len(cursos) - len(vistos)} cursos do Enade 2018 sem linha')
    return [clean(d) for d in cursos.values()]


# Enade 2025: modelo novo do INEP. Não há nota bruta/padronizada nem Conceito
# contínuo — só o PERCENTUAL de concluintes igual ou acima do padrão de
# proficiência e a faixa (1-5). Tampouco há CPC ou IDD (o INEP ainda não os
# publicou para 2025). Entra como ciclo parcial (`_partial`), com um campo
# próprio `pp` (percentual 0-100) que NÃO é comparável ao ENADE contínuo `e`.
# Publicado em duas planilhas: Licenciaturas (26/05/2026) e Medicina (07/07/2026).
# O Enamed 2026 (Medicina, 16/12/2026) tem o mesmo leiaute e o mesmo modelo.
#
# ATENÇÃO: o ano NÃO identifica o modelo. Os bacharelados e tecnólogos de 2025
# (10/12/2026) saíram com nota contínua (0-5). Por isso os registros
# do modelo novo levam a marca `_mn`, e é ela, não `y`, que o app consulta.

CT_2025 = {  # grafias da planilha 2025 -> as dos demais ciclos (filtros do app)
    'Comunitária/ Confessional': 'Comunitária/Confessional',
}
OA_2025 = {'Centro Universitario': 'Centro Universitário'}  # grafia do Enamed 2026
MODAL_2025 = {'1': 'Educação Presencial',  # o Enamed 2026 traz o código, não o nome
              'presencial': 'Educação Presencial', 'ead': 'Educação a Distância',
              'educação presencial': 'Educação Presencial',
              'educação a distância': 'Educação a Distância'}


def _area_2025(area, grau):
    """'MATEMÁTICA ' + 'LICENCIATURA' -> 'MATEMÁTICA (LICENCIATURA)', o nome
    que os ciclos 2017/2021 usam; 'MEDICINA' e 'Letras - Inglês' ficam como estão."""
    area = ' '.join(s(area).split())
    grau = s(grau).upper()
    if grau == 'LICENCIATURA' and area != 'Letras - Inglês':
        return f'{area} (LICENCIATURA)'
    return area


def _pct(v):
    v = fnum(v)
    return None if v is None else round(v * 100, 1)


def extract_enade_2025(path, modelo_novo=True):
    """Conceito Enade 2025/Enamed 2026 — ciclo parcial, sem CPC/IDD.

    modelo_novo=True:  colunas 17-18 = total e % de concluintes >= padrão (`pp`).
    modelo_novo=False: colunas 17-18 = nota bruta e Conceito contínuo (`e`).
    O cabeçalho é conferido: trocar os dois gravaria percentual como nota.
    """
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb.worksheets[0]
    out = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0:
            esperado = 'Percentual' if modelo_novo else 'Conceito Enade (Contínuo)'
            if not s(r[17]).startswith(esperado) or 'Faixa' not in s(r[18]):
                raise SystemExit(f'{path}: leiaute inesperado, coluna 18 = {r[17]!r}')
        if i == 0 or not r or not isinstance(r[0], int):
            continue  # cabeçalho e notas de rodapé
        ct = s(r[8]).replace('\u200b', '').strip()
        grau = s(r[3]).capitalize()
        d = {
            'y': r[0], 'ar': _area_2025(r[2], r[3]), 'g': grau, 'ci': iint(r[4]),
            'ie': s(r[5]), 'sg': s(r[6]), 'o': OA_2025.get(s(r[7]), s(r[7])), 'ct': CT_2025.get(ct, ct),
            'cc': iint(r[9]), 'm': MODAL_2025.get(s(r[10]).lower(), s(r[10])),
            'mu': s(r[12]), 'u': s(r[13]), 'ni': iint(r[14]), 'np': iint(r[15]),
            'pf': iint(r[18]),
            '_partial': 1,
        }
        if modelo_novo:
            d['pp'], d['_mn'] = _pct(r[17]), 1
        else:
            d['e'] = fnum(r[17])
        out.append(clean(d))
    wb.close()
    return out


# ===== Main =====

def main():
    print(f'Lendo arquivos de {IN_DIR}')
    d17 = extract_cpc_2017(os.path.join(IN_DIR, 'CPC_2017.xlsx'))
    print(f'  CPC 2017: {len(d17)} cursos')
    d18 = extract_2018(os.path.join(IN_DIR, 'conceito_enade_2018.xlsx'),
                       os.path.join(IN_DIR, 'IDD_2018.xlsx'),
                       os.path.join(IN_DIR, 'CPC_2018.xlsx'))
    print(f'  CPC 2018: {len(d18)} cursos')
    n_mu, n_tab, residuais = normalizar_municipios(d18, IN_DIR)
    print(f'    Municípios normalizados: {n_mu} registros '
          f'({n_mu - n_tab} pelo Código do Município, {n_tab} pela tabela local)')
    if residuais:
        print(f'    ! {len(residuais)} município(s) sem grafia acentuada em nenhuma '
              f'fonte — acrescente a MUNICIPIOS_SO_EM_2018:')
        for r in residuais:
            print(f'      {r}')
    d19 = extract_cpc_2019(os.path.join(IN_DIR, 'CPC_2019.xlsx'))
    print(f'  CPC 2019: {len(d19)} cursos')
    d21 = extract_cpc_2021(os.path.join(IN_DIR, 'CPC_2021.xlsx'))
    print(f'  CPC 2021: {len(d21)} cursos')
    d22 = extract_cpc_2022(os.path.join(IN_DIR, 'CPC_2022.xlsx'))
    print(f'  CPC 2022: {len(d22)} cursos')
    d23 = extract_cpc_2023(os.path.join(IN_DIR, 'CPC_2023.xlsx'))
    print(f'  CPC 2023: {len(d23)} cursos')

    d25 = (extract_enade_2025(os.path.join(IN_DIR, 'conceito_enade_licenciaturas_2025.xlsx'))
           + extract_enade_2025(os.path.join(IN_DIR, 'conceito_enade_medicina_2025.xlsx')))
    print(f'  ENADE 2025, modelo novo: {len(d25)} cursos (parcial, sem CPC/IDD)')
    d25b = extract_enade_2025(
        os.path.join(IN_DIR, 'conceito_enade_bacharelados_e_tecnologos_2025.xlsx'),
        modelo_novo=False)
    print(f'  ENADE 2025, bacharelados e tecnólogos: {len(d25b)} cursos (parcial, nota contínua)')
    d26 = extract_enade_2025(os.path.join(IN_DIR, 'conceito_enamed_2026.xlsx'))
    print(f'  Enamed 2026 (Medicina): {len(d26)} cursos (parcial, modelo novo)')

    all_courses = d17 + d18 + d19 + d21 + d22 + d23 + d25 + d25b + d26
    print(f'\nTotal cursos consolidados: {len(all_courses)}')

    # Nome real do curso (Censo) -> campo `nc`, só onde a área ENADE (`ar`) esconde
    # o nome (áreas genéricas como "ENGENHARIA"). Ver gerar_cc_nome.py.
    cc_nome = carregar_cc_nome()
    n_fill, n_res = injetar_nomes(all_courses, cc_nome)
    print(f'  Nomes reais: {n_res}/{len(all_courses)} resolvidos no Censo '
          f'({n_res/len(all_courses)*100:.1f}%) | `nc` preenchido em {n_fill} '
          f'({n_fill/len(all_courses)*100:.1f}%, onde difere da área ENADE)')

    # Agrupar por grande área
    groups = defaultdict(list)
    areas_per_group = defaultdict(set)
    cycles_per_group = defaultdict(set)
    ies_per_group = defaultdict(set)
    fora = defaultdict(int)

    for c in all_courses:
        g = group_of(c.get('ar', ''))
        if g is None:
            fora[c.get('ar', '')] += 1
            continue
        groups[g].append(c)
        areas_per_group[g].add(c.get('ar', ''))
        cycles_per_group[g].add(c.get('y'))
        # pelo código do INEP: a sigla falta em parte dos cursos e se repete entre IES
        if c.get('ci') is not None:
            ies_per_group[g].add(c['ci'])

    if fora:
        print(f'  ! áreas sem grande área, descartadas: {dict(fora)}')

    # Escrever cada grande área
    out_dir_docs = os.path.join(BASE, 'docs', 'dados')
    os.makedirs(out_dir_docs, exist_ok=True)

    metadata = {
        'versao': '2.0',
        'gerado_em': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'fonte': 'INEP — Dados Abertos (CPC/ENADE/IDD)',
        'portal': 'https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos',
        'total_cursos': sum(len(lst) for lst in groups.values()),
        'grandes_areas': {},
    }

    print(f'\n== Escrevendo JSONs ==')
    for g in GROUP_ORDER:
        lst = groups.get(g, [])
        # Ordenar por CPC contínuo desc para facilitar inspeção
        lst.sort(key=lambda c: -(c.get('pc') or 0))
        data = {
            'grande_area': g,
            'label': GROUP_LABELS[g],
            'icon': GROUP_ICONS[g],
            'n_cursos': len(lst),
            'n_ies': len(ies_per_group[g]),
            'ciclos': sorted(cycles_per_group[g]),
            'areas': sorted(areas_per_group[g]),
            'cursos': lst,
        }
        out_path = os.path.join(out_dir_docs, f'{g}.json')
        with open(out_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        size = os.path.getsize(out_path)
        metadata['grandes_areas'][g] = {
            'label': GROUP_LABELS[g],
            'icon': GROUP_ICONS[g],
            'n_cursos': len(lst),
            'n_ies': len(ies_per_group[g]),
            'n_areas': len(areas_per_group[g]),
            'ciclos': sorted(cycles_per_group[g]),
            'arquivo': f'dados/{g}.json',
            'tamanho_bytes': size,
        }
        print(f'  {GROUP_ICONS[g]} {g:14}: {len(lst):6} cursos | {size/1024:6.0f} KB | ciclos {sorted(cycles_per_group[g])}')

    # metadata.json
    meta_path = os.path.join(out_dir_docs, 'metadata.json')
    with open(meta_path, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, ensure_ascii=False, separators=(',', ':'))
    print(f'\n  metadata.json: {os.path.getsize(meta_path)} bytes')

    total_size = sum(m['tamanho_bytes'] for m in metadata['grandes_areas'].values())
    print(f'\nTotal docs/dados/: {total_size/1024/1024:.2f} MB')
    print(f'Total cursos: {metadata["total_cursos"]}')


if __name__ == '__main__':
    main()
