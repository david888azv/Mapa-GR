"""
Pipeline do Censo da Educação Superior (INEP) — download → processamento → JSON.

ATUALIZAÇÃO (2026): a partir de 2023, o INEP publica os microdados do
Censo como tabela CURSOS já agregada (1 linha por curso×IES×modalidade
com 200+ colunas de breakdowns por gênero, cor/raça, idade, FIES, PROUNI,
cotas, trancados, formados). Não há mais ALUNO raw (student-level).
Isso simplifica o pipeline e reduz drasticamente o tamanho dos downloads.

Uso:
    python pipeline_censo.py                      # processa ANOS padrão
    python pipeline_censo.py 2023                 # só 2023
    python pipeline_censo.py 2017 2021 2022 2023  # 4 ciclos completos

Saída:
    censo_sup/cache/microdados_*.zip              # ZIP original (cached)
    censo_sup/out/censo_superior_YYYY.json        # agregações por ano
    censo_sup/out/censo_superior_consolidado.json # multi-ano + crescimento
"""

from __future__ import annotations

import gzip
import json
import os
import pathlib
import ssl
import sys
import time
import urllib.request
import zipfile

import duckdb

# -------------------------------------------------------------------
# Config
# -------------------------------------------------------------------
ROOT   = pathlib.Path(__file__).resolve().parent
CACHE  = ROOT / "cache"
OUTDIR = ROOT / "out"
CACHE.mkdir(exist_ok=True)
OUTDIR.mkdir(exist_ok=True)

ANOS_DEFAULT = [2023]

URL_TMPL = "https://download.inep.gov.br/microdados/microdados_censo_da_educacao_superior_{ano}.zip"
# A partir de 2025 o INEP mudou o nome do arquivo (sem o "da").
URL_TMPL_2025 = "https://download.inep.gov.br/microdados/microdados_censo_educacao_superior_{ano}.zip"


def url_ano(ano: int) -> str:
    return (URL_TMPL_2025 if ano >= 2025 else URL_TMPL).format(ano=ano)

# Classificação CINE Brasil: 2 primeiros dígitos da área geral → grande área
# do MAPA-GR. Fonte: tabela CINE-BR do INEP.
CINE_GRANDE_AREA = {
    "00": "servicos",   # Programas básicos e genéricos
    "01": "humanas",    # Educação
    "02": "letras",     # Artes e Humanidades
    "03": "sociais",    # Ciências Sociais, Comunicação e Informação
    "04": "sociais",    # Negócios, Administração e Direito
    "05": "exatas",     # Ciências Naturais, Matemática e Estatística
    "06": "exatas",     # Computação e Tecnologias da Informação
    "07": "engenharias",# Engenharia, Produção e Construção
    "08": "agrarias",   # Agricultura, Silvicultura, Pesca e Veterinária
    "09": "saude",      # Saúde e Bem-estar
    "10": "servicos",   # Serviços
}
GRANDE_AREA_LABEL = {
    "exatas":      "Ciências Exatas e da Terra",
    "engenharias": "Engenharias",
    "saude":       "Ciências da Saúde",
    "agrarias":    "Ciências Agrárias",
    "sociais":     "Ciências Sociais Aplicadas",
    "humanas":     "Ciências Humanas / Educação",
    "letras":      "Linguística, Letras e Artes",
    "servicos":    "Serviços / Programas Básicos",
}

GRAU_LABEL = {"1":"Bacharelado", "2":"Licenciatura", "3":"Tecnológico", "4":"Área básica e sequenciais"}
# "3" (semipresencial) existe a partir de 2025: o Decreto 12.456/2025 fez a
# variável passar de modalidade a "formato de oferta" (dicionário de 2025).
MOD_LABEL  = {"1":"Presencial",  "2":"EAD", "3":"Semipresencial"}

UF_REGIAO = {
    "AC":"N","AM":"N","AP":"N","PA":"N","RO":"N","RR":"N","TO":"N",
    "AL":"NE","BA":"NE","CE":"NE","MA":"NE","PB":"NE","PE":"NE","PI":"NE","RN":"NE","SE":"NE",
    "DF":"CO","GO":"CO","MT":"CO","MS":"CO",
    "ES":"SE","MG":"SE","RJ":"SE","SP":"SE",
    "PR":"S","RS":"S","SC":"S",
}

# Métricas agregadas por linha na view `curso` (pré-somadas pela INEP).
# Chaves curtas para o JSON compacto, mapeadas aos nomes INEP.
METRICS = {
    # totais
    "mat":   "QT_MAT",
    "ing":   "QT_ING",
    "con":   "QT_CONC",
    # vagas / inscritos
    "vg":    "QT_VG_TOTAL",
    "insc":  "QT_INSCRITO_TOTAL",
    # gênero (matrícula ativa)
    "mat_m": "QT_MAT_MASC",
    "mat_f": "QT_MAT_FEM",
    # cor/raça (matrícula ativa)
    "mat_br": "QT_MAT_BRANCA",
    "mat_pr": "QT_MAT_PRETA",
    "mat_pa": "QT_MAT_PARDA",
    "mat_am": "QT_MAT_AMARELA",
    "mat_ind":"QT_MAT_INDIGENA",
    "mat_nd": "QT_MAT_CORND",          # cor/raça não declarada ou sem informação
    # turno
    "mat_d": "QT_MAT_DIURNO",
    "mat_n": "QT_MAT_NOTURNO",
    # faixa etária matrícula
    "mat_17":     "QT_MAT_0_17",
    "mat_18_24":  "QT_MAT_18_24",
    "mat_25_29":  "QT_MAT_25_29",
    "mat_30_34":  "QT_MAT_30_34",
    "mat_35_39":  "QT_MAT_35_39",
    "mat_40_49":  "QT_MAT_40_49",
    "mat_50_59":  "QT_MAT_50_59",
    "mat_60m":    "QT_MAT_60_MAIS",
    # ingressante por forma
    "ing_enem":   "QT_ING_ENEM",
    "ing_vest":   "QT_ING_VESTIBULAR",
    # financiamento
    "mat_fies":     "QT_MAT_FIES",
    "mat_prouni_i": "QT_MAT_PROUNII",
    "mat_prouni_p": "QT_MAT_PROUNIP",
    # cotas
    "mat_rv":     "QT_MAT_RESERVA_VAGA",
    "mat_rv_etn": "QT_MAT_RVETNICO",
    "mat_rv_ep":  "QT_MAT_RVREDEPUBLICA",
    "mat_rv_sr":  "QT_MAT_RVSOCIAL_RF",
    "mat_rv_pd":  "QT_MAT_RVPDEF",
    "mat_rv_out": "QT_MAT_RVDEMAIS",   # sempre derivada: ver DEMAIS_RV
    # deficiência
    "mat_pcd":    "QT_MAT_DEFICIENTE",
    # situação
    "sit_tra": "QT_SIT_TRANCADA",
    "sit_des": "QT_SIT_DESVINCULADO",
}

# Métricas cuja coluna o INEP descontinuou: quando a coluna original não existe
# no ano, a métrica é a soma das colunas que a substituíram. O dicionário de
# dados de 2024 marca QT_MAT_RVETNICO como "válido para os anos de 2009 a 2023"
# e passa a separar a reserva étnica em PPI, quilombolas e povos/comunidades
# tradicionais. A soma dá 310.049 matrículas em 2024 contra 306.423 da coluna
# antiga em 2023 — série contínua, mas a quebra fica registrada no JSON do ano
# (`metricas_derivadas`).
DERIVADAS = {
    "mat_rv_etn": ["QT_MAT_RVPPI", "QT_MAT_RVQUILO", "QT_MAT_RVPOVT"],
}

# Demais tipos de reserva: "outros" mais os que o INEP passou a separar em 2024.
# Os tipos se sobrepõem (um aluno pode ter mais de um), então não somam mat_rv.
DEMAIS_RV = ["QT_MAT_RVOUTROS", "QT_MAT_RVOUTRA", "QT_MAT_RVREFU", "QT_MAT_RVIDOSO",
             "QT_MAT_RVINTERN", "QT_MAT_RVMEDAL", "QT_MAT_RVTRANS"]

SUM_EXPR = ",\n                ".join(
    f"ROUND(SUM(TRY_CAST({col} AS DOUBLE)))::BIGINT AS {alias}"
    for alias, col in METRICS.items()
)


# -------------------------------------------------------------------
# Download
# -------------------------------------------------------------------
def baixar(ano: int) -> pathlib.Path:
    url = url_ano(ano)
    dst = CACHE / f"microdados_censo_superior_{ano}.zip"
    if dst.exists() and dst.stat().st_size > 1_000_000:
        print(f"[{ano}] já em cache ({dst.stat().st_size / 1e6:.1f} MB)")
        return dst
    print(f"[{ano}] baixando {url}")
    # o servidor do INEP não envia o certificado intermediário: se a verificação falhar,
    # aponte CENSO_CA para um .pem com a cadeia completa (não desligue a verificação)
    ctx = ssl.create_default_context(cafile=os.environ.get("CENSO_CA"))
    t0 = time.time()
    with urllib.request.urlopen(url, context=ctx, timeout=60) as r:
        total = int(r.headers.get("Content-Length", 0))
        done = 0
        last = 0
        with open(dst, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
                done += len(chunk)
                now = time.time()
                if now - last > 2:
                    pct = done * 100 / total if total else 0
                    mbs = done / 1e6 / max(now - t0, 0.1)
                    print(f"  {done/1e6:7.1f} MB / {total/1e6:7.1f} MB  ({pct:5.1f}%)  {mbs:5.1f} MB/s")
                    last = now
    print(f"[{ano}] OK: {dst.stat().st_size / 1e6:.1f} MB em {time.time()-t0:.0f} s")
    return dst


# -------------------------------------------------------------------
# ZIP discovery
# -------------------------------------------------------------------
def localizar_csvs(zip_path: pathlib.Path) -> dict:
    """Retorna {'curso': path_interno, 'ies': path_interno_opcional}."""
    with zipfile.ZipFile(zip_path) as z:
        nomes = z.namelist()
    found = {}
    for n in nomes:
        b = n.upper()
        if not b.endswith(".CSV"):
            continue
        if "CURSO" in b and "curso" not in found:
            found["curso"] = n
        elif "TABELA_ALUNO" in b and "aluno" not in found:
            found["aluno"] = n
        elif ("IES" in b or "CADASTRO_IES" in b) and "ies" not in found:
            found["ies"] = n
    return found


def extrair_csv(zip_path: pathlib.Path, membro: str, destino: pathlib.Path) -> pathlib.Path:
    dst = destino / pathlib.Path(membro).name
    if dst.exists() and dst.stat().st_size > 100_000:
        return dst
    with zipfile.ZipFile(zip_path) as z, z.open(membro) as src, open(dst, "wb") as out:
        while chunk := src.read(1 << 22):
            out.write(chunk)
    return dst


# -------------------------------------------------------------------
# Processamento
# -------------------------------------------------------------------
def detectar_encoding(con, csv_path: pathlib.Path) -> str:
    # DuckDB aceita apenas um conjunto específico: UTF-8, CP1252 (Win-1252), etc.
    # INEP publica seus CSVs tipicamente em CP1252 (Windows-1252).
    for enc in ["UTF-8", "CP1252"]:
        try:
            con.execute(
                f"SELECT * FROM read_csv('{csv_path}', delim=';', header=True, "
                f"all_varchar=True, encoding='{enc}', sample_size=1000) LIMIT 1"
            ).fetchone()
            return enc
        except Exception:
            continue
    raise RuntimeError(f"nenhum encoding funcionou para {csv_path}")


# -------------------------------------------------------------------
# Formato de 2025 em diante
# -------------------------------------------------------------------
# O que mudou no Censo 2025 (conferido no dicionário e nos totais):
#  * a tabela CURSO traz só vagas, inscritos e totais (128 colunas); os
#    recortes por sexo, cor/raça, idade, turno, FIES, PROUNI, cotas e PcD
#    estão na tabela ALUNO, que já vem AGREGADA em três níveis SOBREPOSTOS
#    (TP_NIVEL_AGREGACAO 1 = IES, 2 = curso, 3 = local de oferta): cada nível
#    soma as mesmas 10.639.514 matrículas, então só um pode entrar na soma;
#  * no nível 3 as células com até 3 alunos dos recortes vêm suprimidas ("-")
#    por LGPD; os totais (QT_MAT, QT_ING, QT_CONC, turnos, situação) não;
#  * números grandes vêm com ponto de milhar ("1.273") em parte das colunas,
#    e TRY_CAST('1.273' AS INTEGER) devolve 1 em silêncio;
#  * QT_MAT_DIURNO deixou de incluir o integral (o dicionário diz "não inclui
#    matrículas em turno integral"); a série usa DIURNO + INTEGRAL, que bate
#    com o diurno de 2024 e fecha o presencial;
#  * QT_ING_VESTIBULAR (10,2 mi) e QT_ING_ENEM (3,0 mi) excedem os 5,2 mi de
#    ingressantes: incoerentes, ficam fora de 2025;
#  * TP_MODALIDADE_ENSINO ganhou o 3 (semipresencial).
#
# Como a visão é montada: as linhas são os locais de oferta (nível 3), que dão
# a UF do polo como nos anos anteriores. Valor conhecido no nível 3 entra como
# está; o resíduo de cada curso (nível 2, sem supressão, menos os conhecidos)
# é repartido entre os locais suprimidos na proporção de QT_MAT (ou em partes
# iguais quando eles somam zero). Assim o total de cada curso fica exato e só
# a distribuição por UF dos recortes suprimidos é estimada. Vagas e inscritos
# vêm da tabela CURSO em linhas próprias (_origem = 'curso'), com a UF do local
# de oferta do curso ou, quando ausente, a da sede da IES.

# coluna de saída (nome antigo, que METRICS espera) -> colunas 2025 somadas
COLS_2025 = {
    "QT_MAT": ["QT_MAT"], "QT_ING": ["QT_ING"], "QT_CONC": ["QT_CONC"],
    "QT_MAT_MASC": ["QT_MAT_MASC"], "QT_MAT_FEM": ["QT_MAT_FEM"],
    "QT_MAT_BRANCA": ["QT_MAT_BRANCA"], "QT_MAT_PRETA": ["QT_MAT_PRETA"],
    "QT_MAT_PARDA": ["QT_MAT_PARDA"], "QT_MAT_AMARELA": ["QT_MAT_AMARELA"],
    "QT_MAT_INDIGENA": ["QT_MAT_INDIGENA"], "QT_MAT_CORND": ["QT_MAT_CORND"],
    "QT_MAT_DIURNO": ["QT_MAT_DIURNO", "QT_MAT_INTEGRAL"],
    "QT_MAT_NOTURNO": ["QT_MAT_NOTURNO"],
    "QT_MAT_0_17": ["QT_MAT_0_17"], "QT_MAT_18_24": ["QT_MAT_18_24"],
    "QT_MAT_25_29": ["QT_MAT_25_29"], "QT_MAT_30_34": ["QT_MAT_30_34"],
    "QT_MAT_35_39": ["QT_MAT_35_39"], "QT_MAT_40_49": ["QT_MAT_40_49"],
    "QT_MAT_50_59": ["QT_MAT_50_59"], "QT_MAT_60_MAIS": ["QT_MAT_60_MAIS"],
    "QT_MAT_FIES": ["QT_MAT_FIES"], "QT_MAT_PROUNII": ["QT_MAT_PROUNII"],
    "QT_MAT_PROUNIP": ["QT_MAT_PROUNIP"],
    "QT_MAT_RESERVA_VAGA": ["QT_MAT_RESERVA_VAGA"],
    "QT_MAT_RVETNICO": ["QT_MAT_RVPPI", "QT_MAT_RVQUILO", "QT_MAT_RVPOVT"],
    "QT_MAT_RVREDEPUBLICA": ["QT_MAT_RVREDEPUBLICA"],
    "QT_MAT_RVSOCIAL_RF": ["QT_MAT_RVSOCIAL_RF"],
    "QT_MAT_RVPDEF": ["QT_MAT_RVPDEF"],
    "QT_MAT_RVDEMAIS": ["QT_MAT_RVOUTRA", "QT_MAT_RVREFU", "QT_MAT_RVIDOSO",
                        "QT_MAT_RVINTERN", "QT_MAT_RVMEDAL", "QT_MAT_RVTRANS"],
    "QT_MAT_DEFICIENTE": ["QT_MAT_PCD"],
    "QT_SIT_TRANCADA": ["QT_SIT_ALUNO_MAT_TRANCADA"],
    "QT_SIT_DESVINCULADO": ["QT_SIT_ALUNO_DESVINCULADO"],
}
DIMS_2025 = ["CO_IES", "SG_IES", "NO_CURSO", "CO_CURSO", "TP_GRAU_ACADEMICO",
             "TP_MODALIDADE_ENSINO", "TP_CATEGORIA_ADMINISTRATIVA",
             "TP_ORGANIZACAO_ACADEMICA", "CO_CINE_ROTULO", "CO_CINE_AREA_GERAL",
             "CO_CINE_AREA_ESPECIFICA", "CO_CINE_AREA_DETALHADA",
             "NO_CINE_AREA_ESPECIFICA"]


def _num(col: str) -> str:
    """Texto do INEP -> DOUBLE: tira o ponto de milhar; '-' e vazio viram NULL."""
    return f"TRY_CAST(replace({col}, '.', '') AS DOUBLE)"


def montar_curso_raw_2025(con, ano, curso_csv, aluno_csv, ies_csv, enc) -> dict:
    rd = "delim=';', header=True, all_varchar=True, encoding='{}'"
    brutas = sorted({c for cs in COLS_2025.values() for c in cs})
    dims = ", ".join(DIMS_2025)

    con.execute(f"""
        CREATE OR REPLACE TABLE al AS
        SELECT TP_NIVEL_AGREGACAO AS nivel, CO_LOCAL_OFERTA, SG_UF_LO, NO_REGIAO_LO,
               {dims}, {", ".join(brutas)}
        FROM read_csv('{aluno_csv}', {rd.format(enc)})
        WHERE TP_NIVEL_AGREGACAO IN ('2', '3')
    """)
    niveis = dict(con.execute("SELECT nivel, COUNT(*) FROM al GROUP BY 1").fetchall())
    print(f"[{ano}] ALUNO: {niveis.get('2', 0):,} linhas de curso (nível 2), "
          f"{niveis.get('3', 0):,} de local de oferta (nível 3)")

    # Um bloco por coluna bruta: conhecido no nível 3 ou parcela do resíduo.
    alocadas = []
    for b in brutas:
        alocadas.append(f"""
            CASE WHEN l3.{b} = '-' THEN
                GREATEST(COALESCE(c2.{b}_c, 0)
                         - COALESCE(SUM({_num('l3.' + b)}) OVER w, 0), 0)
                * CASE WHEN SUM(CASE WHEN l3.{b} = '-' THEN {_num('l3.QT_MAT')} END) OVER w > 0
                       THEN {_num('l3.QT_MAT')}
                            / SUM(CASE WHEN l3.{b} = '-' THEN {_num('l3.QT_MAT')} END) OVER w
                       ELSE 1.0 / COUNT(CASE WHEN l3.{b} = '-' THEN 1 END) OVER w END
            ELSE {_num('l3.' + b)} END AS {b}""")
    curso_vals = ", ".join(f"{_num(b)} AS {b}_c" for b in brutas)
    con.execute(f"""
        CREATE OR REPLACE TABLE lo AS
        SELECT COALESCE(l3.SG_UF_LO, 'EX') AS SG_UF, l3.NO_REGIAO_LO AS NO_REGIAO,
               {", ".join("l3." + d for d in DIMS_2025)},
               {",".join(alocadas)}
        FROM (SELECT * FROM al WHERE nivel = '3') l3
        LEFT JOIN (SELECT CO_CURSO, {curso_vals} FROM al WHERE nivel = '2') c2
               USING (CO_CURSO)
        WINDOW w AS (PARTITION BY l3.CO_CURSO)
    """)

    # Conferência: por coluna, soma alocada == soma do nível 2 (tolerância de
    # arredondamento); resíduo negativo (conhecidos > total do curso) é zerado
    # pelo GREATEST e apareceria aqui.
    conf = {}
    for b in brutas:
        s3, s2 = con.execute(f"""
            SELECT (SELECT SUM({b}) FROM lo),
                   (SELECT SUM({_num(b)}) FROM al WHERE nivel = '2')
        """).fetchone()
        conf[b] = (s3 or 0) - (s2 or 0)
    ruins = {b: round(d, 1) for b, d in conf.items() if abs(d) > 0.5}
    if ruins:
        print(f"[{ano}] AVISO: alocação não fecha com o nível 2 em {ruins}")
    else:
        print(f"[{ano}] alocação fecha com o nível 2 em todas as {len(brutas)} colunas")

    saida = ",\n".join(
        f"({' + '.join(f'COALESCE({c}, 0)' for c in cs)}) AS {nome}"
        if len(cs) > 1 else f"{cs[0]} AS {nome}"
        for nome, cs in COLS_2025.items())
    nulos = ",\n".join(f"NULL::DOUBLE AS {nome}" for nome in COLS_2025)
    sede = (f"LEFT JOIN (SELECT CO_IES AS _co, SG_UF_IES FROM read_csv('{ies_csv}', "
            f"{rd.format(enc)})) i ON i._co = k.CO_IES") if ies_csv else ""
    # vagas e inscritos são do curso, não do polo: no EAD e no semipresencial vão para a
    # UF da sede, como em 2017-2024 (o local de oferta do curso é só um dos polos)
    uf_k = ("CASE WHEN k.TP_MODALIDADE_ENSINO = '1' THEN COALESCE(k.SG_UF_LO, i.SG_UF_IES) "
            "ELSE i.SG_UF_IES END") if ies_csv else "k.SG_UF_LO"
    con.execute(f"""
        CREATE OR REPLACE VIEW curso_raw AS
        SELECT 'lo' AS _origem, {ano}::VARCHAR AS NU_ANO_CENSO, SG_UF, NO_REGIAO,
               {dims}, {saida},
               NULL::DOUBLE AS QT_VG_TOTAL, NULL::DOUBLE AS QT_INSCRITO_TOTAL
        FROM lo
        UNION ALL
        SELECT 'curso', {ano}::VARCHAR, {uf_k}, k.NO_REGIAO_LO,
               {", ".join("k." + d for d in DIMS_2025)}, {nulos},
               {_num('k.QT_VAGA_TOTAL')}, {_num('k.QT_INSCRITO_TOTAL')}
        FROM read_csv('{curso_csv}', {rd.format(enc)}) k {sede}
    """)
    return {
        "tabela_base": "ALUNO nível 3 (local de oferta) + CURSO (vagas e inscritos)",
        "supressao_lgpd": "recortes suprimidos (≤3 alunos) no local de oferta: "
                          "resíduo do curso repartido pela proporção de matrículas",
        "mat_d": "QT_MAT_DIURNO + QT_MAT_INTEGRAL (em 2025 o diurno exclui o integral)",
        "ing_enem_ing_vest": "omitidos: em 2025 excedem o total de ingressantes",
        "modalidade_3": "semipresencial, nova em 2025 (Decreto 12.456/2025)",
    }


def em_colunas(rows, cols, n_dims, so=None) -> dict:
    """Linhas -> {coluna: [valores]}. Nas métricas fracionárias (recortes repartidos de
    2025) arredonda a soma acumulada, para o total nacional continuar exato."""
    # a 1ª dimensão (UF ou IES) varia mais depressa: assim cada curso-tipo nacional erra no
    # máximo 1 unidade, em vez de juntar o arredondamento de todas as UFs
    rows = sorted(rows, key=lambda r: tuple(str(x) for x in (*r[1:n_dims], r[0])))
    out = {}
    for j, c in enumerate(cols):
        if j < n_dims:
            out[c] = [r[j] for r in rows]
        elif so is None or c in so:
            v, ac, ant = [], 0.0, 0
            for r in rows:
                x = r[j] or 0
                if ac == int(ac) and x == int(x):
                    ac += x; novo = int(ac)
                else:
                    ac += x; novo = round(ac)
                v.append(novo - ant); ant = novo
            out[c] = v
    return out


def processar(zip_path: pathlib.Path, ano: int) -> dict:
    csvs = localizar_csvs(zip_path)
    if "curso" not in csvs:
        raise RuntimeError(f"CSV de CURSOS não encontrado no ZIP {zip_path}")

    work = CACHE / f"{ano}_extraido"
    work.mkdir(exist_ok=True)
    print(f"[{ano}] extraindo CSVs...")
    curso_csv = extrair_csv(zip_path, csvs["curso"], work)
    ies_csv   = extrair_csv(zip_path, csvs["ies"], work) if "ies" in csvs else None
    print(f"[{ano}] CURSO: {curso_csv.stat().st_size/1e6:.1f} MB")

    con = duckdb.connect()
    enc = detectar_encoding(con, curso_csv)
    print(f"[{ano}] encoding: {enc}")

    notas_ano = {}
    filtro_linhas = ""
    if "aluno" in csvs:
        # Formato de 2025 em diante: tabela CURSO só com totais e tabela ALUNO
        # agregada em três níveis sobrepostos (ver montar_curso_raw_2025).
        aluno_csv = extrair_csv(zip_path, csvs["aluno"], work)
        print(f"[{ano}] ALUNO: {aluno_csv.stat().st_size/1e6:.1f} MB")
        notas_ano = montar_curso_raw_2025(con, ano, curso_csv, aluno_csv, ies_csv, enc)
        filtro_linhas = " WHERE _origem = 'lo'"
    else:
        # View do arquivo CURSOS
        con.execute(f"""
            CREATE OR REPLACE VIEW curso_bruto AS
            SELECT * FROM read_csv('{curso_csv}',
                delim=';', header=True, all_varchar=True, encoding='{enc}');
        """)
        # Linhas sem UF (v2.16.1). TP_DIMENSAO 3 traz as vagas e os inscritos do EAD, que o
        # INEP só informa por curso (16 a 19 milhões de vagas por ano): vão para a UF da
        # sede da IES. TP_DIMENSAO 4 são os polos no exterior ("EX"). Até a v2.16.0 as duas
        # ficavam fora de tudo o que usa UF, e a série de vagas saltava em 2025.
        brutas = {r[0] for r in con.execute("DESCRIBE curso_bruto").fetchall()}
        demais = " + ".join(f"COALESCE(TRY_CAST({c} AS DOUBLE), 0)" for c in DEMAIS_RV if c in brutas)
        con.execute(f"""
            CREATE OR REPLACE VIEW curso_raw AS
            SELECT b.* REPLACE (COALESCE(b.SG_UF, CASE WHEN b.TP_DIMENSAO = '4' THEN 'EX'
                                                  ELSE s.SG_UF_IES END) AS SG_UF),
                   {demais} AS QT_MAT_RVDEMAIS
            FROM curso_bruto b
            LEFT JOIN (SELECT CO_IES AS _co, SG_UF_IES FROM read_csv('{ies_csv}', delim=';',
                       header=True, all_varchar=True, encoding='{enc}')) s ON s._co = b.CO_IES
        """)

    # Confere quais colunas existem (nome varia ligeiramente entre anos)
    cols = {r[0] for r in con.execute("DESCRIBE curso_raw").fetchall()}
    derivadas = {k: comps for k, comps in DERIVADAS.items()
                 if METRICS[k] not in cols and all(c in cols for c in comps)}
    disponivel = {k: (v in cols or k in derivadas) for k, v in METRICS.items()}
    if derivadas:
        print(f"[{ano}] métricas derivadas de colunas novas: {derivadas}")
    indisp = [k for k, ok in disponivel.items() if not ok]
    if indisp:
        print(f"[{ano}] métricas ausentes ({len(indisp)}): {indisp}")

    # Re-monta SUM_EXPR só com colunas presentes neste ano
    def peca(alias, col):
        if col in cols:
            return f"ROUND(SUM(TRY_CAST({col} AS DOUBLE)))::BIGINT AS {alias}"
        soma = " + ".join(f"COALESCE(TRY_CAST({c} AS DOUBLE), 0)" for c in derivadas[alias])
        return f"ROUND(SUM({soma}))::BIGINT AS {alias}"
    metrics_used = [alias for alias in METRICS if disponivel[alias]]
    sum_pieces = [peca(alias, METRICS[alias]) for alias in metrics_used]
    sum_expr = ",\n                ".join(sum_pieces)

    # view normalizada com grande área derivada
    con.execute(f"""
        CREATE OR REPLACE VIEW c AS
        SELECT
            NU_ANO_CENSO::INT       AS ano,
            SG_UF                   AS uf,
            NO_REGIAO               AS no_regiao,
            CASE
                WHEN SG_UF IN ('AC','AM','AP','PA','RO','RR','TO') THEN 'N'
                WHEN SG_UF IN ('AL','BA','CE','MA','PB','PE','PI','RN','SE') THEN 'NE'
                WHEN SG_UF IN ('DF','GO','MT','MS') THEN 'CO'
                WHEN SG_UF IN ('ES','MG','RJ','SP') THEN 'SE'
                WHEN SG_UF IN ('PR','RS','SC') THEN 'S'
                WHEN SG_UF = 'EX' THEN 'EX'
                ELSE '?'
            END                     AS regiao,
            CO_IES::INT             AS co_ies,
            {"SG_IES" if "SG_IES" in cols else "NULL"} AS sg_ies,
            NO_CURSO                AS no_curso,
            CO_CURSO                AS co_curso,
            -- sem grau no Censo (vazio; "0" em 2022): área básica de ingresso e os poucos
            -- cursos sequenciais. Até a v2.16.0 essas linhas eram descartadas
            CASE WHEN TP_GRAU_ACADEMICO IN ('1','2','3') THEN TP_GRAU_ACADEMICO ELSE '4' END AS grau,
            TP_MODALIDADE_ENSINO    AS mod,
            TP_CATEGORIA_ADMINISTRATIVA AS cat_adm,
            TP_ORGANIZACAO_ACADEMICA    AS org_acad,
            CO_CINE_ROTULO          AS cine_rot,
            CO_CINE_AREA_GERAL      AS cine_ger,
            CO_CINE_AREA_ESPECIFICA AS cine_esp,
            CO_CINE_AREA_DETALHADA  AS cine_det,
            NO_CINE_AREA_ESPECIFICA AS cine_esp_nome,
            CASE substr(CO_CINE_AREA_GERAL, 1, 2)
                WHEN '00' THEN 'servicos'
                WHEN '01' THEN 'humanas'
                WHEN '02' THEN 'letras'
                WHEN '03' THEN 'sociais'
                WHEN '04' THEN 'sociais'
                WHEN '05' THEN 'exatas'
                WHEN '06' THEN 'exatas'
                WHEN '07' THEN 'engenharias'
                WHEN '08' THEN 'agrarias'
                WHEN '09' THEN 'saude'
                WHEN '10' THEN 'servicos'
                ELSE 'servicos'
            END                     AS ga,
            *
        FROM curso_raw
    """)

    n_rows = con.execute("SELECT COUNT(*) FROM c" + filtro_linhas).fetchone()[0]
    print(f"[{ano}] linhas da tabela CURSO: {n_rows:,}")

    # Carrega o cadastro de IES: sigla + UF/região da SEDE da instituição.
    # A UF da SEDE (SG_UF_IES) é a fonte correta para identificar a IES; o
    # arquivo CURSOS traz a UF do POLO de oferta, que para cursos EAD se
    # espalha por vários estados.
    ies_map = {}
    if ies_csv:
        try:
            con.execute(f"""
                CREATE OR REPLACE VIEW ies_raw AS
                SELECT * FROM read_csv('{ies_csv}', delim=';', header=True,
                    all_varchar=True, encoding='{enc}');
            """)
            rows = con.execute(
                "SELECT CO_IES::INT, SG_IES, NO_IES, SG_UF_IES FROM ies_raw"
            ).fetchall()
            ies_map = {r[0]: {"sg": r[1], "nome": r[2], "uf": r[3]} for r in rows}
            print(f"[{ano}] mapa IES carregado: {len(ies_map)} entradas")
        except Exception as e:
            print(f"[{ano}] aviso: não carregou IES.csv: {e}")

    # -------------------------------------------------------------------
    # Agregações
    # -------------------------------------------------------------------
    def agg(group_cols):
        sel = ", ".join(group_cols)
        bruto = sum_expr.replace("ROUND(SUM(", "(SUM(").replace("))::BIGINT AS", "))::DOUBLE AS")
        sql = f"""
            SELECT {sel},
                {bruto}
            FROM c
            WHERE {" AND ".join(g + " IS NOT NULL" for g in group_cols)}
            GROUP BY {sel}
        """
        rows = con.execute(sql).fetchall()
        return rows, [d[0] for d in con.description]

    def to_records(rows, cols):
        out = []
        for r in rows:
            rec = {}
            for k, v in zip(cols, r):
                if isinstance(v, float):
                    v = round(v)
                if v is None or v == "" or v == 0:
                    continue
                rec[k] = v
            out.append(rec)
        return out

    print(f"[{ano}] agregando...")

    # 1. Grande área × modalidade × grau
    rows_a1, cols_a1 = agg(["ga", "mod", "grau"])
    # 2. Região × grande área × modalidade × grau
    rows_a2, cols_a2 = agg(["regiao", "ga", "mod", "grau"])
    # 3. UF × grande área × modalidade × grau
    rows_a3, cols_a3 = agg(["uf", "ga", "mod", "grau"])
    # 4. Cat.Administrativa × modalidade × grau (público/privado/comunitário)
    rows_cat, cols_cat = agg(["cat_adm", "mod", "grau"])

    # 5. Top 500 IES por total de matrículas (linha agregada)
    con.execute(f"""
        CREATE OR REPLACE TABLE top_ies AS
        SELECT co_ies,
               ANY_VALUE(sg_ies) AS sg_ies,
               ANY_VALUE(cat_adm) AS cat_adm,
               ANY_VALUE(org_acad) AS org_acad,
               ANY_VALUE(uf) AS uf,
               ANY_VALUE(regiao) AS regiao,
               ROUND(SUM(TRY_CAST(QT_MAT AS DOUBLE)))::BIGINT AS n_mat
        FROM c WHERE co_ies IS NOT NULL
        GROUP BY co_ies
        ORDER BY n_mat DESC, co_ies  -- desempate: sem ele, IES empatadas na 500ª posição trocavam entre execuções
        LIMIT 500
    """)
    ies_list = con.execute("SELECT * FROM top_ies").fetchall()
    ies_cols_out = [d[0] for d in con.description]

    # A partir do cadastro de IES: completa a sigla ausente e — sobretudo —
    # corrige UF/região para a SEDE da IES. O ANY_VALUE(uf) acima vinha do
    # arquivo CURSOS (UF do polo de oferta) e, para IES com EAD, podia devolver
    # um estado arbitrário (ex.: a UnB aparecia em 'AC'/'N' em vez de 'DF'/'CO').
    if ies_map:
        i_uf  = ies_cols_out.index("uf")
        i_reg = ies_cols_out.index("regiao")
        patched = []
        for r in ies_list:
            r = list(r)
            info = ies_map.get(r[0])
            if info:
                if not r[1] and info.get("sg"):
                    r[1] = info["sg"]
                if info.get("uf"):
                    r[i_uf]  = info["uf"]
                    r[i_reg] = UF_REGIAO.get(info["uf"], r[i_reg])
            patched.append(tuple(r))
        ies_list = patched

    rows_ies, cols_ies = agg(["co_ies", "mod", "grau"])
    top_codes = {r[0] for r in ies_list}
    rows_ies = [r for r in rows_ies if r[0] in top_codes]

    # 6. Top 1000 cursos (CO_CURSO é curso na IES — identifica oferta única)
    con.execute(f"""
        CREATE OR REPLACE TABLE top_cursos AS
        SELECT co_curso,
               ANY_VALUE(no_curso) AS no_curso,
               ANY_VALUE(ga) AS ga,
               ANY_VALUE(grau) AS grau,
               ANY_VALUE(mod) AS mod,
               ANY_VALUE(sg_ies) AS sg_ies,
               ANY_VALUE(co_ies) AS co_ies,
               ANY_VALUE(uf) AS uf,
               ROUND(SUM(TRY_CAST(QT_MAT AS DOUBLE)))::BIGINT AS n_mat
        FROM c WHERE co_curso IS NOT NULL
        GROUP BY co_curso
        ORDER BY n_mat DESC, co_curso
        LIMIT 1000
    """)
    curso_list = con.execute("SELECT * FROM top_cursos").fetchall()
    curso_cols_out = [d[0] for d in con.description]

    # Corrige sigla e UF do curso a partir do cadastro de IES (sede). O
    # ANY_VALUE(sg_ies)/ANY_VALUE(uf) acima vinha da tabela CURSOS — sg_ies é
    # nulo nesse arquivo e a UF é a do polo de oferta (arbitrária p/ EAD). Usa
    # co_ies (determinístico, 1 por curso) para puxar sigla/UF da instituição.
    if ies_map:
        j_co  = curso_cols_out.index("co_ies")
        j_sg  = curso_cols_out.index("sg_ies")
        j_uf  = curso_cols_out.index("uf")
        patched = []
        for r in curso_list:
            r = list(r)
            info = ies_map.get(r[j_co])
            if info:
                if not r[j_sg] and info.get("sg"):
                    r[j_sg] = info["sg"]
                if info.get("uf"):
                    r[j_uf] = info["uf"]
            patched.append(tuple(r))
        curso_list = patched

    # Tabelas da página (v2.16.1): todas as dimensões dos filtros numa só, em colunas
    tabela = em_colunas(*agg(["uf", "ga", "cat_adm", "mod", "grau"]), 5)
    tab_ies = em_colunas(*agg(["co_ies", "ga", "cat_adm", "mod", "grau"]), 5,
                         so=("mat", "ing", "con"))

    # 7. CINE área específica × modalidade × grau
    rows_cine, cols_cine = agg(["cine_esp", "mod", "grau"])
    # Nomes canônicos das áreas específicas
    cine_nomes = dict(con.execute(
        "SELECT DISTINCT cine_esp, cine_esp_nome FROM c WHERE cine_esp IS NOT NULL"
    ).fetchall())

    # 8. Totais gerais (nacional)
    tot = con.execute(f"""
        SELECT COUNT(*) FILTER (WHERE {filtro_linhas[7:] or "TRUE"}) AS linhas_curso,
               {sum_expr}
        FROM c
    """).fetchone()
    tot_cols = ["linhas_curso"] + metrics_used

    # -------------------------------------------------------------------
    # Empacotar
    # -------------------------------------------------------------------
    result = {
        "ano": ano,
        "fonte": "INEP — Censo da Educação Superior — microdados CURSOS",
        "url_origem": url_ano(ano),
        "gerado_em": time.strftime("%Y-%m-%d %H:%M:%S"),
        "n_linhas_curso": n_rows,
        "metrica_keys": list(METRICS.keys()),
        "metricas_ausentes_neste_ano": [k for k, v in disponivel.items() if not v],
        "metricas_derivadas": {k: " + ".join(v) for k, v in derivadas.items()},
        **({"notas_formato": notas_ano} if notas_ano else {}),
        "totais_nacional": dict(zip(tot_cols, tot)),
        "referencias": {
            "grande_area_label": GRANDE_AREA_LABEL,
            "grau_label": GRAU_LABEL,
            "modalidade_label": MOD_LABEL,
            "uf_regiao": UF_REGIAO,
            "cine_esp_nomes": cine_nomes,
            "ies_top500": [dict(zip(ies_cols_out, r)) for r in ies_list],
            "cursos_top1000": [dict(zip(curso_cols_out, r)) for r in curso_list],
        },
        "agregacoes": {
            "por_ga_mod_grau":       to_records(rows_a1, cols_a1),
            "por_reg_ga_mod_grau":   to_records(rows_a2, cols_a2),
            "por_uf_ga_mod_grau":    to_records(rows_a3, cols_a3),
            "por_cat_mod_grau":      to_records(rows_cat, cols_cat),
            "por_ies_mod_grau":      to_records(rows_ies, cols_ies),
            "por_cine_mod_grau":     to_records(rows_cine, cols_cine),
        },
        "tabela": tabela, "tabela_ies": tab_ies,
        "ies": {str(k): [v["sg"], v["nome"], v["uf"]] for k, v in ies_map.items()},
    }

    out_path = OUTDIR / f"censo_superior_{ano}.json"
    out_path.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    with gzip.open(str(out_path) + ".gz", "wt", encoding="utf-8") as g:
        g.write(json.dumps(result, ensure_ascii=False, separators=(",", ":")))

    raw_mb = out_path.stat().st_size / 1e6
    gz_mb  = pathlib.Path(str(out_path) + ".gz").stat().st_size / 1e6
    print(f"[{ano}] JSON: {raw_mb:.2f} MB raw | {gz_mb:.2f} MB gzip")

    mat_total = result["totais_nacional"].get("mat")
    ing_total = result["totais_nacional"].get("ing")
    con_total = result["totais_nacional"].get("con")
    print(f"[{ano}] Totais nacionais: matric={mat_total:,} ing={ing_total:,} conc={con_total:,}")

    return {
        "ano": ano, "raw_mb": raw_mb, "gz_mb": gz_mb,
        "out_path": str(out_path), "result": result,
    }


# -------------------------------------------------------------------
# Consolidado multi-ano (crescimento)
# -------------------------------------------------------------------
def consolidar(anos_processados: list[dict]) -> None:
    if len(anos_processados) < 2:
        print("Só um ano processado; consolidado multi-ano pulado.")
        return

    anos = sorted(r["ano"] for r in anos_processados)
    por_ano = {r["ano"]: r["result"] for r in anos_processados}

    consolidado = {
        "anos": anos,
        "fonte": "INEP — Censo da Educação Superior — consolidado multi-ano",
        "gerado_em": time.strftime("%Y-%m-%d %H:%M:%S"),
        "totais_nacionais_por_ano": {
            ano: por_ano[ano]["totais_nacional"] for ano in anos
        },
        "metricas_ausentes_por_ano": {
            ano: por_ano[ano]["metricas_ausentes_neste_ano"] for ano in anos
            if por_ano[ano]["metricas_ausentes_neste_ano"]
        },
        "referencias": {k: por_ano[anos[-1]]["referencias"][k] for k in
                        ("grande_area_label", "grau_label", "modalidade_label", "uf_regiao")},
        # uma linha por uf x grande área x categoria x modalidade x grau, em colunas
        "tabela_por_ano": {ano: por_ano[ano]["tabela"] for ano in anos},
        # uma linha por IES x grande área x categoria x modalidade x grau
        "tabela_ies_por_ano": {ano: por_ano[ano]["tabela_ies"] for ano in anos},
        # cadastro do Censo mais recente em que a IES aparece: [sigla, nome, UF da sede]
        "ies": {k: v for ano in anos for k, v in por_ano[ano]["ies"].items()},
    }

    # Deltas e CAGR para totais nacionais
    if len(anos) >= 2:
        tot = consolidado["totais_nacionais_por_ano"]
        primeiro, ultimo = anos[0], anos[-1]
        n_anos = ultimo - primeiro
        cagr = {}
        for metrica in por_ano[ultimo]["metrica_keys"]:
            v0 = tot[primeiro].get(metrica) or 0
            v1 = tot[ultimo].get(metrica)  or 0
            if v0 > 0 and v1 > 0 and n_anos > 0:
                cagr[metrica] = round(((v1/v0) ** (1/n_anos) - 1) * 100, 2)
        consolidado["cagr_pct_{}_{}".format(primeiro, ultimo)] = cagr
        consolidado["variacao_total_{}_{}".format(primeiro, ultimo)] = {
            m: round((tot[ultimo].get(m, 0) / tot[primeiro].get(m, 1) - 1) * 100, 1)
            for m in por_ano[ultimo]["metrica_keys"]
            if tot[primeiro].get(m) and tot[ultimo].get(m) is not None
        }

    out_path = OUTDIR / "censo_superior_consolidado.json"
    out_path.write_text(json.dumps(consolidado, ensure_ascii=False, separators=(",", ":")))
    with gzip.open(str(out_path) + ".gz", "wt", encoding="utf-8") as g:
        g.write(json.dumps(consolidado, ensure_ascii=False, separators=(",", ":")))
    raw_mb = out_path.stat().st_size / 1e6
    gz_mb  = pathlib.Path(str(out_path) + ".gz").stat().st_size / 1e6
    print(f"Consolidado multi-ano: {raw_mb:.2f} MB raw | {gz_mb:.2f} MB gzip")


def main(anos):
    print(f"Anos a processar: {anos}")
    resultados = []
    for a in anos:
        z = baixar(a)
        resultados.append(processar(z, a))

    print()
    print("=" * 60)
    print("RESUMO — tamanhos por ano")
    print("=" * 60)
    for s in resultados:
        print(f"  {s['ano']}: {s['raw_mb']:7.2f} MB raw | {s['gz_mb']:6.2f} MB gzip")
    total_raw = sum(s["raw_mb"] for s in resultados)
    total_gz  = sum(s["gz_mb"]  for s in resultados)
    print(f"  TOTAL:   {total_raw:7.2f} MB raw | {total_gz:6.2f} MB gzip")

    consolidar(resultados)


if __name__ == "__main__":
    argv = sys.argv[1:]
    anos = [int(a) for a in argv] if argv else ANOS_DEFAULT
    main(anos)
