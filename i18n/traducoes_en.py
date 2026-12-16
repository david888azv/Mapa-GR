# -*- coding: utf-8 -*-
"""
Tabela PT -> EN do MAPA-GR. Aplicada por gerar_ingles.py sobre as paginas de
docs/, que continuam sendo as unicas editaveis a mao.

Regra: cada chave e um trecho LITERAL da pagina em portugues e tem de aparecer
nela exatamente uma vez. Chave que nao bate = o gerador para. E assim que se
evita a versao inglesa silenciosamente defasada.

CUIDADO QUE ESTA TABELA TEM E QUE UMA TRADUCAO EM BLOCO NAO TERIA: nestas
paginas, a mesma palavra e ora rotulo, ora DADO. Em

    <input type="checkbox" class="cat-chk" value="Pública Federal" checked> Pública Federal

o `value=` casa com o dado do INEP e o texto depois do `>` e o rotulo. As chaves
daqui incluem o `>` e o `</label>` de proposito, para pegar so o rotulo. Traduzir
o `value=` quebraria o filtro sem erro visivel — a tela ficaria simplesmente
vazia.

Nao se traduz: siglas e nomes proprios (CPC, ENADE, IDD, IGC, INEP, SINAES, UF,
e-MEC, MAPA-GR), nomes de instituicao e de curso (que sao dados), e as chaves de
objeto do JS.
"""

INDEX = [
    # nomes das regioes nos graficos, tabelas e relatorios (v2.10.4)
    ("const regionLabels = { N: 'Norte', NE: 'Nordeste', CO: 'Centro-Oeste', SE: 'Sudeste', S: 'Sul' };",
     "const regionLabels = { N: 'North', NE: 'Northeast', CO: 'Central-West', SE: 'Southeast', S: 'South' };"),

    # ------------------------------------------------------------------ <head>
    ("<title>MAPA-GR — Análise da Graduação Brasileira (INEP/SINAES)</title>",
     "<title>MAPA-GR — Analysis of Brazilian Undergraduate Education (INEP/SINAES)</title>"),

    ('content="MAPA-GR — Análise da graduação brasileira a partir dos indicadores '
     'SINAES/INEP (CPC, ENADE, IDD, IGC). Dados de 35.449 cursos (69.821 avaliações) em 9 grandes áreas.">',
     'content="MAPA-GR — Analysis of Brazilian undergraduate education through the official '
     'SINAES/INEP indicators (CPC, ENADE, IDD, IGC). Data on 35,449 programmes (69,821 assessments) across 9 '
     'broad fields.">'),

    ('<meta property="og:title" content="MAPA-GR — Análise da Graduação Brasileira (INEP/SINAES)">',
     '<meta property="og:title" content="MAPA-GR — Analysis of Brazilian Undergraduate '
     'Education (INEP/SINAES)">'),

    ('<meta property="og:description" content="Sistema interativo e gratuito para explorar os '
     'indicadores da graduação brasileira (CPC, ENADE, IDD, IGC): 35.449 cursos, 69.821 avaliações, 9 grandes '
     'áreas, dados públicos do INEP/SINAES.">',
     '<meta property="og:description" content="A free, interactive system for exploring the '
     'indicators of Brazilian undergraduate education (CPC, ENADE, IDD, IGC): 35,449 '
     'programmes, 69,821 assessments, 9 broad fields, public data from INEP/SINAES.">'),

    ('<meta name="twitter:title" content="MAPA-GR — Análise da Graduação Brasileira (INEP/SINAES)">',
     '<meta name="twitter:title" content="MAPA-GR — Analysis of Brazilian Undergraduate '
     'Education (INEP/SINAES)">'),

    ('<meta name="twitter:description" content="Indicadores da graduação brasileira (CPC, '
     'ENADE, IDD, IGC) de 35.449 cursos, em 9 grandes áreas. Dados públicos do INEP/SINAES.">',
     '<meta name="twitter:description" content="Indicators of Brazilian undergraduate '
     'education (CPC, ENADE, IDD, IGC) for 35,449 programmes across 9 broad fields. Public '
     'data from INEP/SINAES.">'),

    ('<meta property="og:image:alt" content="DA ciência — Ciência com dados. Educação com evidência.">',
     '<meta property="og:image:alt" content="DA ciência — Science with data. Education with evidence.">'),

    ('<meta name="twitter:image:alt" content="DA ciência — Ciência com dados. Educação com evidência.">',
     '<meta name="twitter:image:alt" content="DA ciência — Science with data. Education with evidence.">'),

    # --------------------------------------------------------------- cabecalho
    ('<button class="menu-toggle" id="menuToggle" aria-label="Abrir filtros">☰</button>',
     '<button class="menu-toggle" id="menuToggle" aria-label="Open filters">☰</button>'),

    ("<h1><span>MAPA-GR</span> — Análise da Graduação Brasileira (INEP/SINAES)</h1>",
     "<h1><span>MAPA-GR</span> — Brazilian Undergraduate Education (INEP/SINAES)</h1>"),

    # ------------------------------------------------------------ barra lateral
    ('style="width:100%;">↺ Trocar instituição de referência</button>',
     'style="width:100%;">↺ Change reference institution</button>'),

    ("<h3>🔍 Buscar (sigla, curso ou área)</h3>",
     "<h3>🔍 Search (acronym, programme or field)</h3>"),

    ('<label><input type="checkbox" id="searchEnabled"> Filtrar por texto</label>',
     '<label><input type="checkbox" id="searchEnabled"> Filter by text</label>'),

    ('placeholder="ex: UFPE, Biomédica, ENGENHARIA, código e-MEC"',
     'placeholder="e.g.: UFPE, Biomédica, ENGENHARIA, e-MEC code"'),

    ('Casa a sigla da IES, o nome do curso ou a área ENADE (acento‑insensível). '
     'Ex.: "Biomédica" acha a Engenharia Biomédica.</p>',
     'Matches the institution acronym, the programme name or the ENADE field '
     '(accent-insensitive). Data are in Portuguese: e.g. "Biomédica" finds Engenharia '
     'Biomédica (Biomedical Engineering).</p>'),

    ("<h3>Área (multiselecionar)</h3>", "<h3>Field (multi-select)</h3>"),
    ("<h3>Ciclo</h3>", "<h3>Assessment cycle</h3>"),
    ("<h3>Grau</h3>", "<h3>Degree type</h3>"),

    ('value="Licenciatura" checked> Licenciatura</label>',
     'value="Licenciatura" checked> Teaching degree</label>'),
    ('value="Bacharelado" checked> Bacharelado</label>',
     'value="Bacharelado" checked> Bachelor\'s</label>'),
    ('value="Outro" checked> Tecnólogo/Outro</label>',
     'value="Outro" checked> Technologist / other</label>'),

    ("<h3>Modalidade</h3>", "<h3>Delivery mode</h3>"),
    ('value="Presencial" checked> Presencial</label>',
     'value="Presencial" checked> On campus</label>'),
    ('value="EAD" checked> EAD</label>',
     'value="EAD" checked> Distance learning</label>'),

    ("<h3>Categoria</h3>", "<h3>Institution type</h3>"),
    ('value="Pública Federal" checked> Pública Federal</label>',
     'value="Pública Federal" checked> Federal public</label>'),
    ('value="Pública Estadual" checked> Pública Estadual</label>',
     'value="Pública Estadual" checked> State public</label>'),
    ('value="Pública Municipal" checked> Pública Municipal</label>',
     'value="Pública Municipal" checked> Municipal public</label>'),
    ('value="Privada sem fins lucrativos" checked> Priv. s/ fins</label>',
     'value="Privada sem fins lucrativos" checked> Private non-profit</label>'),
    ('value="Privada com fins lucrativos" checked> Priv. c/ fins</label>',
     'value="Privada com fins lucrativos" checked> Private for-profit</label>'),
    ('value="Comunitária/Confessional" checked> Comunit./Confes.</label>',
     'value="Comunitária/Confessional" checked> Community/denominational</label>'),
    ('value="Especial" checked> Especial</label>',
     'value="Especial" checked> Special</label>'),

    ("<h3>Faixa CPC/ENADE</h3>", "<h3>CPC/ENADE band</h3>"),
    ('<label title="Cursos sem faixa divulgada pelo INEP (SC)"><input type="checkbox" class="pf-chk" value="0"> Sem conceito</label>',
     '<label title="Programmes with no band published by INEP (SC)"><input type="checkbox" class="pf-chk" value="0"> No score</label>'),
    ("<h3>Top IES: mínimo de cursos</h3>", "<h3>Top institutions: minimum programmes</h3>"),
    ('title="Só entram no Top IES as instituições com pelo menos este número de cursos no recorte"',
     'title="Only institutions with at least this many programmes in the selection enter the Top institutions chart"'),
    ('<option value="1">1 (sem mínimo)</option>', '<option value="1">1 (no minimum)</option>'),
    ("ℹ️ <b>${ocultos.length} curso(s) fora deste recorte pelo filtro de Faixa</b> (${det})${refTxt}. Médias, distribuição, ranking e Top IES não os incluem.",
     "ℹ️ <b>${ocultos.length} programme(s) left out of this selection by the Band filter</b> (${det})${refTxt}. Averages, distribution, ranking and Top institutions do not include them."),
    ("cursor:pointer;\">Mostrar todas as faixas</button>", "cursor:pointer;\">Show all bands</button>", 2),
    # aviso no recorte vazio (v2.11.1)
    ("ℹ️ <b>${ocultos.length} curso(s) atendem a estes filtros, mas estão fora do recorte pelo filtro de Faixa</b> (${det}). Cursos com <b>sem conceito</b> (SC) não receberam faixa do INEP naquele ciclo.",
     "ℹ️ <b>${ocultos.length} programme(s) match these filters but are left out by the Band filter</b> (${det}). Programmes with <b>no score</b> (SC) received no band from INEP in that cycle."),
    ("main.innerHTML = '<div class=\"card\"><h2>Nenhum curso encontrado</h2>' + extra + '</div>';",
     "main.innerHTML = '<div class=\"card\"><h2>No programme found</h2>' + extra + '</div>';"),
    ("let extra = '<p>Ajuste os filtros na barra lateral.</p>';",
     "let extra = '<p>Adjust the filters in the sidebar.</p>';"),
    ("const refTxt = nRef ? ` — <b>${nRef} deles da ${escHtml(REF_NOME)}</b>` : '';",
     "const refTxt = nRef ? ` — <b>${nRef} of them from ${escHtml(REF_NOME)}</b>` : '';"),
    ("function rotuloFaixa(c) { return c.pf != null ? 'Faixa ' + c.pf : 'sem conceito'; }",
     "function rotuloFaixa(c) { return c.pf != null ? 'Band ' + c.pf : 'no score'; }"),

    ("<h3>Região</h3>", "<h3>Region</h3>"),
    ('value="N" checked> Norte</label>', 'value="N" checked> North</label>'),
    ('value="NE" checked> Nordeste</label>', 'value="NE" checked> Northeast</label>'),
    ('value="CO" checked> Centro-Oeste</label>', 'value="CO" checked> Central-West</label>'),
    ('value="SE" checked> Sudeste</label>', 'value="SE" checked> Southeast</label>'),
    ('value="S" checked> Sul</label>', 'value="S" checked> South</label>'),

    ("<h3>UF (Estado)</h3>", "<h3>State (UF)</h3>"),
    ('cursor:pointer;">Todos</button>', 'cursor:pointer;">All</button>', 2),
    ('cursor:pointer;">Nenhum</button>', 'cursor:pointer;">None</button>', 2),

    ("<h3>Métrica principal</h3>", "<h3>Main metric</h3>"),
    ('<option value="pc" selected>CPC contínuo</option>',
     '<option value="pc" selected>CPC (continuous)</option>'),
    ('<option value="e">ENADE contínuo</option>',
     '<option value="e">ENADE (continuous)</option>'),
    ('<option value="ip">IDD (contínuo/padronizado)</option>',
     '<option value="ip">IDD (continuous/standardised)</option>'),
    ('<option value="dr">% Doutores (padronizada)</option>',
     '<option value="dr">% with doctorate (standardised)</option>'),
    ('<option value="ms">% Mestres (padronizada)</option>',
     '<option value="ms">% with master\'s (standardised)</option>'),
    ('<option value="rg">Regime de trabalho (pad)</option>',
     '<option value="rg">Faculty contract type (std)</option>'),
    ('<option value="nf">Infraestrutura (pad)</option>',
     '<option value="nf">Infrastructure (std)</option>'),
    ('<option value="op">Org. Didático-Ped. (pad)</option>',
     '<option value="op">Teaching organisation (std)</option>'),
    ('<option value="pp">% concl. ≥ padrão (Enade 2025/2026)</option>',
     '<option value="pp">% graduates ≥ standard (Enade 2025/2026)</option>'),

    ('onclick="analisar()">Analisar</button>', 'onclick="analisar()">Analyse</button>'),
    ('onclick="marcarTodos()">Marcar todos</button>',
     'onclick="marcarTodos()">Select all</button>'),
    ('onclick="desmarcarTodos()">Desmarcar todos</button>',
     'onclick="desmarcarTodos()">Clear all</button>'),
    ('onclick="exportReport()">Relatório</button>',
     'onclick="exportReport()">Report</button>'),
    ('onclick="exportCSV()">Exportar CSV</button>',
     'onclick="exportCSV()">Export CSV</button>'),
    ('margin-top:8px;">⚔️ Comparar cursos entre UFs</button>',
     'margin-top:8px;">⚔️ Compare programmes across states</button>'),
    ('margin-top:4px;">🏆 TOP 10 / 27 — Cursos mais e menos bem avaliados</button>',
     'margin-top:4px;">🏆 TOP 10 / 27 — Best and worst rated programmes</button>'),
    ('margin-top:16px;">📊 Estatísticas ENADE</button>',
     'margin-top:16px;">📊 ENADE statistics</button>'),
    ('margin-top:4px;">📈 Censo Ed. Superior 2017-2025</button>',
     'margin-top:4px;">📈 Higher Education Census 2017-2025</button>'),
    # aviso e janela de metodologia da evasao (v2.12.1)
    ('<span class="urg">URGENTE!</span>Módulo de Evasão adicionado<br>Procure no menu lateral</p>',
     '<span class="urg">URGENT!</span>Dropout module added<br>Look for it in the side menu</p>'),
    ('🚪 Evasão por curso: como o INEP calcula</h2>',
     '🚪 Dropout by programme: how INEP computes it</h2>'),
    ('text-align:center;">Indicadores de Trajetória da Educação Superior (INEP)</p>',
     'text-align:center;">Higher Education Trajectory Indicators (INEP)</p>'),
    ('<h3>De onde vêm os dados</h3>',
     '<h3>Where the data come from</h3>'),
    ('<p>O INEP acompanha cada turma de ingressantes, curso a curso e ano a ano, pelo Censo da Educação Superior. O MAPA-GR usa as turmas que ingressaram de <b>2010</b> a <b>2021</b>, cada uma seguida até o último ano que o INEP publicou para ela: <b>10 anos</b> nas turmas de 2010 a 2016 (a de 2010 até 2019, …, a de 2016 até 2025) e menos nas mais recentes (a de 2021, 5 anos, até 2025).</p>',
     '<p>INEP follows each entering class, programme by programme and year by year, through the Higher Education Census. MAPA-GR uses the classes that entered from <b>2010</b> to <b>2021</b>, each followed up to the last year INEP published for it: <b>10 years</b> for the 2010 to 2016 classes (2010 up to 2019, …, 2016 up to 2025) and fewer for the most recent ones (2021: 5 years, up to 2025).</p>'),
    ('<h3>A situação de cada aluno</h3>',
     '<h3>Each student’s status</h3>'),
    ('<p>A cada ano, o aluno da turma <b>concluiu</b>, <b>desistiu</b>, <b>faleceu</b> ou <b>permanece</b> no curso (matriculado ou com a matrícula trancada). As contagens se acumulam ano após ano.</p>',
     '<p>Each year, a student of the class has <b>graduated</b>, <b>dropped out</b>, <b>died</b> or <b>remains</b> in the programme (enrolled or on leave). The counts accumulate year after year.</p>'),
    ('<h3>A taxa de desistência</h3>',
     '<h3>The dropout rate</h3>'),
    ('<p><b>Desistência acumulada = desistentes ÷ (ingressantes − falecidos)</b>, contados até o ano da medida. A taxa de conclusão usa a mesma conta, com os concluintes, e o que sobra é a permanência.</p>',
     '<p><b>Cumulative dropout = dropouts ÷ (entrants − deaths)</b>, counted up to the year of the measurement. The completion rate uses the same formula with the graduates, and the remainder is retention.</p>'),
    ('<h3>Os três momentos da medida</h3>',
     '<h3>The three measurement points</h3>'),
    ('<p><b>Fim do 1º ano</b>, o próprio ano de ingresso. <b>Fim do prazo do curso</b>, o ano previsto para a turma se formar: ano de ingresso + prazo mínimo de integralização − 1, com o prazo que o INEP registra para cada curso. <b>Fim do acompanhamento</b>, a taxa final (de 2019 a 2025, conforme a turma). Se o prazo do curso termina depois do fim do acompanhamento, o curso fica de fora da taxa no prazo.</p>',
     '<p><b>End of 1st year</b>, the entry year itself. <b>End of standard duration</b>, the year the class is expected to graduate: entry year + minimum completion time − 1, with the time INEP records for each programme. <b>End of follow-up</b>, the final rate (2019 to 2025, depending on the class). If the programme’s standard duration ends after the follow-up does, the programme is left out of the rate at the end of standard duration.</p>'),
    ('<p><b>Observação sobre o prazo:</b> o prazo que o INEP registra costuma ser um ano maior que a duração usual do curso (Física: 5 anos; Direito e Engenharia Civil: 6; Medicina: 7). Por isso, a medida no fim do prazo dá à turma um ano a mais. Exemplo: no bacharelado em Física, a turma de 2016 deveria se formar no fim de 2019, mas o fim do prazo do INEP é 2020.</p>',
     '<p><b>A note on standard duration:</b> the duration INEP records is usually one year longer than the programme’s usual length (Physics: 5 years; Law and Civil Engineering: 6; Medicine: 7). The measurement at the end of standard duration therefore gives the class one extra year. Example: in the Physics bachelor’s degree, the 2016 class should graduate at the end of 2019, but INEP’s end of standard duration is 2020.</p>'),
    ('<h3>Ao juntar cursos</h3>',
     '<h3>When programmes are pooled</h3>'),
    ('<p>Num recorte (área, estado, rede…), o painel soma desistentes, ingressantes e falecidos de todos os cursos e só então divide: cada curso pesa pelo número de ingressantes, como faz o INEP. Curso a curso, a conta reproduz a taxa publicada pelo INEP.</p>',
     '<p>For a subset (field, state, sector…), the panel adds up the dropouts, entrants and deaths of all programmes and only then divides: each programme weighs by its number of entrants, as INEP does. Programme by programme, the calculation reproduces the rate INEP publishes.</p>'),
    ('<h3>Cuidado de leitura</h3>',
     '<h3>Reading caveat</h3>'),
    ('<p>Quem <b>troca de curso</b>, mesmo dentro da mesma instituição, conta como desistente: a taxa mede a saída do curso, não necessariamente do ensino superior. Turmas pequenas dão taxas instáveis.</p>',
     '<p>A student who <b>changes programme</b>, even within the same institution, counts as a dropout: the rate measures leaving the programme, not necessarily higher education. Small classes give unstable rates.</p>'),
    ('<h3>Como analisar no painel de Evasão</h3>',
     '<h3>How to analyse in the Dropout panel</h3>'),
    ('<li>Marque uma ou mais <b>Turmas de ingresso</b>, de 2010 a 2021; as turmas marcadas são somadas.</li>',
     '<li>Tick one or more <b>Entering classes</b>, from 2010 to 2021; the ticked classes are added up.</li>'),
    ('<li>Escolha o <b>Momento da medida</b>: fim do 1º ano, fim do prazo do curso ou fim do acompanhamento.</li>',
     '<li>Choose the <b>Point of measurement</b>: end of 1st year, end of standard duration or end of follow-up.</li>'),
    ('<li>Defina o recorte: <b>Grande Área</b> ou <b>Área de avaliação</b>, <b>Grau</b>, <b>Modalidade</b>, <b>Região</b>, <b>UF</b>, <b>Categoria Administrativa</b> e, se quiser, a <b>sigla da IES</b>.</li>',
     '<li>Set the subset: <b>Broad field</b> or <b>Assessment area</b>, <b>Degree type</b>, <b>Delivery mode</b>, <b>Region</b>, <b>State</b>, <b>Institution type</b> and, if you wish, the <b>institution acronym</b>.</li>'),
    ('<li>Ajuste o <b>Mínimo de ingressantes</b> (padrão: 20) e clique em <b>Atualizar Estatísticas</b>.</li>',
     '<li>Adjust the <b>Minimum entrants</b> (default: 20) and click <b>Update statistics</b>.</li>'),
    ('<li>Leia o resultado nas abas <b>Visão geral</b>, <b>Por recorte</b>, <b>Evasão × CPC</b>, <b>Cursos</b> e <b>Menor evasão</b>, e exporte em CSV, TXT ou PNG.</li>',
     '<li>Read the results in the <b>Overview</b>, <b>By breakdown</b>, <b>Dropout × CPC</b>, <b>Programmes</b> and <b>Lowest dropout</b> tabs, and export as CSV, TXT or PNG.</li>'),
    ('font-weight:700;cursor:pointer;">OK, abrir o painel de Evasão</button>',
     'font-weight:700;cursor:pointer;">OK, open the Dropout panel</button>'),
    # botao da pagina de evasao (v2.12.0)
    ('title="Desistência e conclusão por curso, turmas de 2010 a 2021 acompanhadas por até 10 anos (INEP)">🚪 Evasão por curso (INEP)</button>',
     'title="Dropout and completion by programme, 2010 to 2021 entering classes followed for up to 10 years (INEP)">🚪 Dropout by programme (INEP)</button>'),
    # ======================================================================
    # Strings do JAVASCRIPT. Aqui mora o cuidado principal desta tabela: ao
    # lado de rotulo de interface ha nome de instituicao, sigla e chave de
    # objeto. So entra o que e mostrado ao leitor.
    # ======================================================================

    # --------------------------------------------- rotulos das metricas
    ("pc:'CPC contínuo', e:'ENADE contínuo', ip:'IDD (pad/cont)',",
     "pc:'CPC (continuous)', e:'ENADE (continuous)', ip:'IDD (std/cont)',"),
    ("dr:'% Doutores (pad)', ms:'% Mestres (pad)', rg:'Regime trab. (pad)',",
     "dr:'% w/ doctorate (std)', ms:'% w/ MSc (std)', rg:'Contract type (std)',"),
    # NB: nada de apostrofe nas traducoes que vao para dentro de string JS de
    # aspas simples — um "master's" ali fecha a string e quebra a pagina inteira.
    # Foi o que aconteceu na primeira geracao; por isso existe testar_ingles.py.
    ("nf:'Infraestrutura (pad)', op:'Org. Didático-Ped. (pad)',",
     "nf:'Infrastructure (std)', op:'Teaching org. (std)',"),
    ("pp:'% concl. ≥ padrão (Enade 2025/2026)'", "pp:'% graduates ≥ standard (Enade 2025/2026)'"),

    # --------------------------------------------- modal de licenca/creditos
    ("Monitoramento e Análise da Formação Acadêmica na Graduação</p>",
     "Monitoring and Analysis of Undergraduate Education</p>"),
    ("v${VERSION} — Dezembro 2026</p>", "v${VERSION} — December 2026</p>"),
    ("Prof. Titular David Lima Azevedo</p>", "Prof. David Lima Azevedo, Full Professor</p>"),
    ("Grupo de Dinâmica e Ab Initio (GDAI) · Núcleo de Estrutura da Matéria · Instituto de Física — UnB<br>",
     "Dynamics and Ab Initio Group (GDAI) · Matter Structure Centre · Institute of Physics — UnB<br>"),

    ("<p><strong>Fonte dos dados:</strong> <strong>Portal de Dados Abertos do INEP</strong>",
     "<p><strong>Data source:</strong> <strong>INEP Open Data Portal</strong>"),
    ("</a>) — dados públicos e de livre acesso (INEP/MEC), Lei de Acesso à Informação "
     "(n. 12.527/2011). URLs de download documentadas no arquivo <strong>help-doc.html</strong> "
     "(botão <strong>? Ajuda / Documentação</strong> na barra lateral).</p>",
     "</a>) — public, freely accessible data (INEP/MEC) under the Brazilian Freedom of "
     "Information Act (no. 12.527/2011). Download URLs are documented in "
     "<strong>help-doc.html</strong> (the <strong>? Help / Documentation</strong> button in "
     "the sidebar).</p>"),

    ("<p>Ao utilizar este software, você concorda com os seguintes termos:</p>",
     "<p>By using this software, you agree to the following terms:</p>"),
    ("<li>Não remover, alterar ou ocultar informações de <strong>autoria</strong> ou "
     "créditos do desenvolvedor.</li>",
     "<li>Not to remove, alter or conceal <strong>authorship</strong> information or "
     "developer credits.</li>"),
    ('<li>Manter a identificação <strong>"Prof. David L. Azevedo"</strong> e '
     '<strong>"MAPA-GR"</strong> <strong>em todas as cópias, resultados obtidos e '
     'aplicativos derivados</strong>.</li>',
     '<li>To keep the attribution <strong>"Prof. David L. Azevedo"</strong> and '
     '<strong>"MAPA-GR"</strong> <strong>in every copy, in results obtained and in derived '
     'applications</strong>.</li>'),

    ("<strong>Soluções sob medida:</strong> também desenvolvemos análises específicas para "
     "qualquer curso de graduação de qualquer instituição do país. Contato:",
     "<strong>Tailored analyses:</strong> we also produce specific analyses for any "
     "undergraduate programme at any institution in the country. Contact:"),
    ("· conheça o projeto em <a href=\"https://daciencia.org\"",
     "· learn about the project at <a href=\"https://daciencia.org\""),

    ("<strong>Como citar:</strong> AZEVEDO, D. L. <em>MAPA-GR — um sistema interativo para "
     "monitoramento e análise da graduação brasileira: aplicação a dados do Censo e do ENADE "
     "com estudo de caso da UnB, das Ciências Exatas e da Física</em>. Physicae Organum, "
     "v. 11, n. 1, 2026. DOI:",
     "<strong>How to cite:</strong> AZEVEDO, D. L. <em>MAPA-GR — um sistema interativo para "
     "monitoramento e análise da graduação brasileira: aplicação a dados do Censo e do ENADE "
     "com estudo de caso da UnB, das Ciências Exatas e da Física</em> [in Portuguese]. "
     "Physicae Organum, vol. 11, no. 1, 2026. DOI:"),

    (">Concordo e desejo continuar</button>", ">I agree and wish to continue</button>"),

    # --------------------------------------------- seletor de instituicao
    ('placeholder="Buscar por sigla, nome, UF ou categoria (ex.: UFMG, UEMA, privada, DF)…"',
     'placeholder="Search by acronym, name, state or category (e.g.: UFMG, UEMA, privada, DF)…"'),
    ('>Escolha a instituição de referência</h2>', '>Choose the reference institution</h2>'),
    ('''            Selecione <strong>uma instituição</strong>, pública ou privada. Ela será usada como
            referência — <span style="color:#E91E63;font-weight:700;">destacada em vermelho</span> — na comparação com
            os demais cursos de cada área.</p>''',
     '''            Select <strong>one institution</strong>, public or private. It will be used as the
            reference — <span style="color:#E91E63;font-weight:700;">highlighted in red</span> — when compared with
            the other programmes in each field.</p>'''),
    (">Mostrando 400 de ${arr.length.toLocaleString('pt-BR')}. Digite para refinar.</div>",
     ">Showing 400 of ${arr.length.toLocaleString('en-GB')}. Type to narrow down.</div>"),
    ("Nenhuma institui\\u00e7\\u00e3o encontrada.", "No institution found."),
    ("const MSG_BLOQ = 'Contate o desenvolvedor.';", "const MSG_BLOQ = 'Contact the developer.';"),

    # --------------------------------------------- estado e carregamento
    ('<p id="loadingMsg">Carregando metadata...</p>', '<p id="loadingMsg">Loading metadata...</p>'),
    ("`Área desconhecida: ${slug}`", "`Unknown field: ${slug}`"),
    ("setStatus(`Carregando ${meta.label}...`)", "setStatus(`Loading ${meta.label}...`)"),
    ("textContent = `Carregando ${META.grandes_areas[slug].label}...`",
     "textContent = `Loading ${META.grandes_areas[slug].label}...`"),
    ("Erro ao carregar metadata.json: ${e.message}", "Failed to load metadata.json: ${e.message}"),
    ("setStatus('Buscando em todas as áreas…')", "setStatus('Searching all fields…')"),
    ("setStatus('Filtro vazio')", "setStatus('No results')"),
    ("'🔎 Busca global (todas as áreas)'", "'🔎 Global search (all fields)'", 2),
    ('🔎 <b>Busca global</b> por "<b>${escHtml(f.searchTerm)}</b>" nas 9 grandes áreas. <b>Grau, Modalidade, Categoria, Faixa e Região</b> valem sempre; <b>Área, Ciclo e UF</b> valem quando você desmarca alguma opção (com tudo marcado, a busca cobre todas as áreas, ciclos e UFs).',
     '🔎 <b>Global search</b> for "<b>${escHtml(f.searchTerm)}</b>" across the 9 broad fields. <b>Degree, Mode, Category, Band and Region</b> always apply; <b>Field, Cycle and State</b> apply when you untick some option (with everything ticked, the search covers every field, cycle and state).'),
    ("${partialCount} sem CPC composto", "${partialCount} without a composite CPC"),
    ('<b>Aviso metodológico:</b> ${nSemCPC} curso(s) desta análise vêm do Enade 2025 dos bacharelados e tecnólogos, para os quais o INEP ainda não publicou o CPC. Para esses cursos, o rank usa a <b>faixa ENADE</b> como proxy, e indicadores como % Doutores, Infraestrutura e Regime de Trabalho não estão disponíveis.',
     '<b>Methodological note:</b> ${nSemCPC} programme(s) in this analysis come from the 2025 Enade for bachelor and technologist programmes, for which INEP has not published the CPC yet. For these programmes the ranking uses the <b>ENADE band</b> as a proxy, and indicators such as % with doctorate, Infrastructure and Contract type are not available.'),
    ('<b>Aviso metodológico — modelo novo do Enade:</b> ${nNovo} curso(s) desta análise foram avaliados no <b>modelo novo</b> do INEP (Licenciaturas e Medicina em 2025; Medicina, pelo Enamed, em 2026). Não há nota contínua: o Conceito Enade sai do <b>percentual de concluintes igual ou acima do padrão de proficiência</b> (coluna ENADE, com %). O INEP ainda não publicou CPC nem IDD desses ciclos, e a faixa do modelo novo <b>não é diretamente comparável</b> à dos demais cursos. Para ranquear esses cursos, escolha a métrica <b>% concl. ≥ padrão (Enade 2025/2026)</b>.',
     '<b>Methodological note — new Enade model:</b> ${nNovo} programme(s) in this analysis were assessed under the <b>new model</b> of INEP (teacher-education degrees and Medicine in 2025; Medicine, through Enamed, in 2026). There is no continuous score: the Enade Concept is derived from the <b>percentage of graduates at or above the proficiency standard</b> (ENADE column, shown with %). INEP has not yet published CPC or IDD for these cycles, and the new-model band is <b>not directly comparable</b> with that of the other programmes. To rank these programmes, choose the metric <b>% graduates ≥ standard (Enade 2025/2026)</b>.'),
    ('title="Modelo novo do Enade: % de concluintes igual ou acima do padrão de proficiência"',
     'title="New Enade model: % of graduates at or above the proficiency standard"'),
    ("+'% ≥ padrão (modelo novo)'", "+'% ≥ standard (new model)'"),
    ("setStatus(`${cursos.length} cursos mostrados em ${global ? 'todas as áreas (busca)' : CURRENT.label}`)",
     "setStatus(`${cursos.length} programmes shown in ${global ? 'all fields (search)' : CURRENT.label}`)"),

    # --------------------------------------------- caixas de numeros e tabela
    ("<div class=\"label\">Cursos filtrados${nCursos < cursos.length ? ` (${cursos.length} avaliações)` : ''}</div>",
     "<div class=\"label\">Programmes${nCursos < cursos.length ? ` (${cursos.length} assessments)` : ''}</div>"),
    ('<div class="label">UFs</div>', '<div class="label">States</div>'),
    ("<div class=\"label\">${metricaLabel} (média${vals.length && vals.length < cursos.length ? ', n=' + vals.length : ''})</div>",
     "<div class=\"label\">${metricaLabel} (mean${vals.length && vals.length < cursos.length ? ', n=' + vals.length : ''})</div>"),
    ('<div class="label">Faixa 5</div>', '<div class="label">Band 5</div>'),
    ('<div class="label">Faixa 4</div>', '<div class="label">Band 4</div>'),
    ('<div class="label">Faixa 3</div>', '<div class="label">Band 3</div>'),
    ('<div class="label">Faixa 2</div>', '<div class="label">Band 2</div>'),
    ('<div class="label">Faixa 1</div>', '<div class="label">Band 1</div>'),
    ("<h2>Ranking (${cursos.length}, mostrando top ${showLimit}) — por ${metricaLabel}</h2>",
     "<h2>Ranking (${cursos.length}, showing top ${showLimit}) — by ${metricaLabel}</h2>"),
    ("<th>Sigla</th><th>UF</th><th>Ano</th><th>G</th><th>M</th>",
     "<th>Acronym</th><th>State</th><th>Year</th><th>Deg.</th><th>Mode</th>"),
    ("<th>Área / Município</th>", "<th>Field / municipality</th>"),
    ('<th title="Código e-MEC da IES e do curso, como divulgados pelo INEP">e-MEC<br>IES / curso</th>',
     '<th title="e-MEC code of the institution and of the programme, as published by INEP">'
     'e-MEC<br>inst. / progr.</th>'),
    ("<th>Faixa</th><th>CPC cont</th>", "<th>Band</th><th>CPC cont.</th>"),
    ('title="Códigos e-MEC vigentes na inscrição do ENADE ${c.y}"',
     'title="e-MEC codes in force at ENADE ${c.y} registration"'),

    # --------------------------------------------- graficos
    ("<h2>Distribuição por Faixa</h2>", "<h2>Distribution by band</h2>"),
    ("<h2>Top 15 IES — ${metricaLabel}${f.minIes > 1 ? ` (IES com ≥ ${f.minIes} cursos)` : ''}</h2>",
     "<h2>Top 15 institutions — ${metricaLabel}${f.minIes > 1 ? ` (institutions with ≥ ${f.minIes} programmes)` : ''}</h2>"),
    ("<h2>Cursos por UF</h2>", "<h2>Programmes by state</h2>"),
    ("cpc: { rot: 'Faixa CPC', cor: null },", "cpc: { rot: 'CPC band', cor: null },"),
    ("e18: { rot: 'Faixa ENADE 2025 (sem CPC)', cor: '#90A4AE' },", "e18: { rot: 'ENADE band 2025 (no CPC)', cor: '#90A4AE' },"),
    ("e25: { rot: 'Conceito Enade, modelo novo (2025/2026)', cor: '#7E57C2' }", "e25: { rot: 'Enade score, new model (2025/2026)', cor: '#7E57C2' }"),
    ("if (n.cpc) partes.push(`${n.cpc} de faixa CPC`);", "if (n.cpc) partes.push(`${n.cpc} with a CPC band`);"),
    ("if (n.e18) partes.push(`${n.e18} de faixa ENADE sem CPC`);", "if (n.e18) partes.push(`${n.e18} with an ENADE band and no CPC`);"),
    ("if (n.e25) partes.push(`${n.e25} de Conceito Enade no modelo novo`);", "if (n.e25) partes.push(`${n.e25} with a new-model Enade score`);"),
    ('As contagens por faixa somam escalas diferentes: ${partes.join(\', \')}. O gráfico "Distribuição por Faixa" separa cada uma.',
     'The band counts add up different scales: ${partes.join(\', \')}. The "Distribution by band" chart shows each one separately.'),
    ("<h2>Evolução temporal — ${metricaLabel}</h2>", "<h2>Trend over time — ${metricaLabel}</h2>"),
    ("labels: faixas.map(fx => `Faixa ${fx}`)", "labels: faixas.map(fx => `Band ${fx}`)"),
    # aparece nos dois graficos; cada chave leva o contexto que a distingue
    ("title: { display: true, text: 'Nº de cursos' }",
     "title: { display: true, text: 'No. of programmes' }", 2),
    ("`Cursos: ${p.n}`", "`Programmes: ${p.n}`"),
    ("`UFs: ${p.ufs.join(', ')}`", "`States: ${p.ufs.join(', ')}`"),
    ("label: `${METRIC_LABELS[metrica]} — média`", "label: `${METRIC_LABELS[metrica]} — mean`"),

    # --------------------------------------------- avisos
    ("toast('Nenhuma aba carregada')", "toast('No tab loaded')", 2),
    ("toast('Nenhum curso no filtro atual')", "toast('No programme matches the current filter')"),
    ("toast(`Relatório salvo: ${filename}`)", "toast(`Report saved: ${filename}`)"),
    ("toast('Nada a exportar')", "toast('Nothing to export')"),
    ("toast(`${cursos.length} cursos exportados`)", "toast(`${cursos.length} programmes exported`)"),
    # ------------------------------------------------------------------------
    # Os nomes das 9 GRANDES AREAS vem de dados/metadata.json, que e compartilhado
    # com a versao em portugues e nao se duplica. Em vez de traduzir o dado, a
    # pagina em ingles sobrescreve os rotulos depois de carregar o JSON. As
    # CHAVES (exatas, saude, ...) continuam as mesmas — sao elas que ligam ao
    # arquivo de cada area; so o que se le na tela muda.
    # ------------------------------------------------------------------------
    ("""        META = await r.json();
        renderTabs();""",
     """        META = await r.json();
        const _EN_GRANDES_AREAS = {
            exatas: 'Exact and Earth Sciences', biologicas: 'Biological Sciences',
            engenharias: 'Engineering', saude: 'Health Sciences',
            agrarias: 'Agricultural Sciences', sociais: 'Applied Social Sciences',
            humanas: 'Humanities', letras: 'Linguistics, Literature and Arts',
            tecnologos: 'Technologist Programmes'
        };
        for (const k in _EN_GRANDES_AREAS) {
            if (META.grandes_areas[k]) META.grandes_areas[k].label = _EN_GRANDES_AREAS[k];
        }
        renderTabs();"""),

    # o `.replace(/Ciências /,'')` encurtava o rotulo portugues; em ingles nao ha
    # o que encurtar, e o replace vira inofensivo — fica, para nao mexer no PT.
    ("${m.icon} ${m.label.replace(/Ciências /,'')} <span class=\"count\" title=\"avaliações (curso × ciclo)\">"
     "(${m.n_cursos.toLocaleString('pt-BR')})</span>",
     "${m.icon} ${m.label.replace(/Ciências /,'')} <span class=\"count\" title=\"assessments (programme × cycle)\">"
     "(${m.n_cursos.toLocaleString('en-US')})</span>"),

    ("★ ${REF_NOME} (${nRefCursos} curso${nRefCursos>1?'s':''}${nRefCursos < unbCursos.length ? `, ${unbCursos.length} avaliações` : ''})",
     "★ ${REF_NOME} (${nRefCursos} programme${nRefCursos>1?'s':''}${nRefCursos < unbCursos.length ? `, ${unbCursos.length} assessments` : ''})"),

    ('<div class="label">IES</div>', '<div class="label">Institutions</div>'),

    # O rotulo da area vem DUAS vezes de lugares diferentes: de metadata.json
    # (ja traduzido acima, alimenta as abas) e de dentro do arquivo da propria
    # area, que e o que abastece CURRENT.label — o titulo do cartao. Sem esta
    # segunda passagem, as abas ficavam em ingles e o cartao em portugues.
    ("""        CURRENT = await loadArea(slug);""",
     """        CURRENT = await loadArea(slug);
        if (META.grandes_areas[slug]) CURRENT.label = META.grandes_areas[slug].label;"""),

    ('style="background:#607D8B;color:#fff;margin-top:4px;">? Ajuda / Documentação</button>',
     'style="background:#607D8B;color:#fff;margin-top:4px;">? Help / Documentation</button>'),
    ('title="Rever os termos de uso, a fonte dos dados e como citar o MAPA-GR">📜 Termos de uso</button>',
     'title="Review the terms of use, the data source and how to cite MAPA-GR">📜 Terms of use</button>'),
    # ajuda rapida (v2.11.2)
    ('title="Os três passos para montar uma busca ou análise">🧭 Ajuda rápida: como pesquisar</button>',
     'title="The three steps to build a search or analysis">🧭 Quick help: how to search</button>'),
    ("🧭 Como pesquisar no MAPA-GR</h2>", "🧭 How to search MAPA-GR</h2>"),
    ("Três passos para montar uma busca ou análise.</p>", "Three steps to build a search or analysis.</p>"),
    ("'Escolha o que comparar.', 'Clique na aba da grande área, no alto da tela (Exatas, Engenharias, Saúde…). Na barra lateral, marque as <b>Áreas</b> ENADE, um único <b>Ciclo</b> (assim o ranking não mistura avaliações de anos diferentes), o <b>Grau</b>, a <b>Modalidade</b> e a <b>Categoria</b>. Para achar uma instituição ou um curso, marque <b>Filtrar por texto</b> e digite a sigla, o nome ou o código e-MEC (ex.: “UFPE Engenharia”).'",
     "'Choose what to compare.', 'Click the broad-field tab at the top of the screen (Exact Sciences, Engineering, Health…). In the sidebar, tick the ENADE <b>Fields</b>, a single <b>Cycle</b> (so the ranking does not mix assessments from different years), the <b>Degree type</b>, the <b>Delivery mode</b> and the <b>Category</b>. To find an institution or a programme, tick <b>Filter by text</b> and type the acronym, the name or the e-MEC code (e.g. “UFPE Engenharia”).'"),
    ("'Ajuste a abrangência.', 'A <b>Faixa CPC/ENADE</b> abre só com 3, 4 e 5: marque também 1, 2 e <b>Sem conceito</b> para ver todos os cursos. Restrinja por <b>Região</b> e <b>UF</b>, se quiser, e escolha a <b>Métrica principal</b>: CPC contínuo até o ciclo 2023, ENADE contínuo para os bacharelados e tecnólogos de 2025, ou % concl. ≥ padrão para licenciaturas (2025) e Medicina (2025 e 2026).'",
     "'Set the scope.', 'The <b>CPC/ENADE band</b> filter starts with only 3, 4 and 5 ticked: also tick 1, 2 and <b>No score</b> to see every programme. Narrow down by <b>Region</b> and <b>State</b> if you wish, and pick the <b>Main metric</b>: continuous CPC up to the 2023 cycle, continuous ENADE for the 2025 bachelor and technologist programmes, or % of graduates at or above the standard for teacher-education degrees (2025) and Medicine (2025 and 2026).'"),
    ("'Clique em Analisar.', 'Aparecem o resumo, a distribuição por faixa, o ranking e o Top IES, com a sua instituição de referência destacada (★). <b>Relatório</b> e <b>Exportar CSV</b> levam o resultado; o Comparador, as Estatísticas ENADE e o Censo completam a análise.'",
     "'Click Analyse.', 'You get the summary, the distribution by band, the ranking and the Top institutions, with your reference institution highlighted (★). <b>Report</b> and <b>Export CSV</b> take the results with you; the Comparator, the ENADE Statistics and the Census pages round off the analysis.'"),
    ("Detalhes de cada indicador estão em <b>? Ajuda / Documentação</b>, na barra lateral.</p>",
     "Details on each indicator are under <b>? Help / Documentation</b> in the sidebar.</p>"),
    ('font-weight:700;cursor:pointer;">Entendi</button>', 'font-weight:700;cursor:pointer;">Got it</button>'),
    ('title="Pedir um ajuste, apontar um dado errado ou sugerir uma melhoria">💡 Sugerir melhoria</button>',
     'title="Ask for a change, report wrong data or suggest an improvement">💡 Suggest an improvement</button>'),
    ('<p style="font-size:11px;color:#7F8C8D;margin-bottom:6px;">Clique no cabeçalho para reordenar.</p>',
     '<p style="font-size:11px;color:#7F8C8D;margin-bottom:6px;">Click a column header to sort.</p>'),
]


COMPARADOR = [
    # nomes das regioes nos graficos, tabelas e relatorios (v2.10.4)
    ("const REGION_LABELS = { N:'Norte', NE:'Nordeste', CO:'Centro-Oeste', SE:'Sudeste', S:'Sul' };",
     "const REGION_LABELS = { N:'North', NE:'Northeast', CO:'Central-West', SE:'Southeast', S:'South' };"),

    # ------------------------------------------------------------------ <head>
    ('content="MAPA-GR — Comparador Especial de Cursos por UF. Compare até 10 cursos da '
     'mesma área em UFs diferentes.">',
     'content="MAPA-GR — Special programme comparator by state. Compare up to 10 programmes '
     'in the same field across different Brazilian states.">'),
    ("<title>MAPA-GR — Comparador Especial / TOP 10</title>",
     "<title>MAPA-GR — Special Comparator / TOP 10</title>"),
    ('<meta property="og:title" content="MAPA-GR — Comparador Especial / TOP 10">',
     '<meta property="og:title" content="MAPA-GR — Special Comparator / TOP 10">'),
    ('<meta property="og:description" content="Compare até 10 cursos da mesma área em UFs '
     'diferentes pelos indicadores do INEP/SINAES (CPC, ENADE, IDD).">',
     '<meta property="og:description" content="Compare up to 10 programmes in the same field '
     'across different states, using the INEP/SINAES indicators (CPC, ENADE, IDD).">'),

    # --------------------------------------------------------------- cabecalho
    ('<h1 id="pageTitle"><span>MAPA-GR</span> — Comparador Especial (IFES por UFs)</h1>',
     '<h1 id="pageTitle"><span>MAPA-GR</span> — Special Comparator (institutions by state)</h1>'),
    ("            ← Voltar\n", "            ← Back\n"),

    # ------------------------------------------------------------ passos 1 a 5
    ("<h3>1. Grande Área</h3>", "<h3>1. Broad field</h3>"),
    ('<option value="">— escolha —</option>', '<option value="">— choose —</option>'),
    ("<h3>2. Curso / Área</h3>", "<h3>2. Programme / field</h3>"),
    ('<select id="areaSelect" class="select-full" disabled><option value="">— selecione a '
     'grande área —</option></select>',
     '<select id="areaSelect" class="select-full" disabled><option value="">— select the '
     'broad field —</option></select>'),
    ('<p class="hint">Apenas um curso por comparação.</p>',
     '<p class="hint">One programme per comparison.</p>'),
    ("<h3>3. UFs (até 10)</h3>", "<h3>3. States (up to 10)</h3>"),
    ("Selecione o curso primeiro</span>", "Select the programme first</span>", 6),
    ('<p class="uf-count">Selecionadas: <strong id="ufCount">0</strong>/10</p>',
     '<p class="uf-count">Selected: <strong id="ufCount">0</strong>/10</p>'),
    ('<h3 id="stepThresholdsTitle">4. Faixas mínimas</h3>',
     '<h3 id="stepThresholdsTitle">4. Minimum bands</h3>'),
    ('<p class="hint" id="stepThresholdsHint">Filtros aplicados ao selecionar o melhor curso '
     'de cada UF.</p>',
     '<p class="hint" id="stepThresholdsHint">Filters applied when picking the best programme '
     'in each state.</p>'),
    ('<h3 id="stepTipoTitle">5. Tipo de IES</h3>',
     '<h3 id="stepTipoTitle">5. Institution type</h3>'),
    ('value="pub" checked style="margin-right:6px;accent-color:var(--roxo);"> Pública</label>',
     'value="pub" checked style="margin-right:6px;accent-color:var(--roxo);"> Public</label>'),
    ('value="priv" checked style="margin-right:6px;accent-color:var(--roxo);"> Privada</label>',
     'value="priv" checked style="margin-right:6px;accent-color:var(--roxo);"> Private</label>'),
    ('<p class="hint" id="stepTipoHint">Ambas marcadas: mostra a melhor pública <em>e</em> a '
     'melhor privada de cada UF. Só uma: a melhor daquele tipo por UF.</p>',
     '<p class="hint" id="stepTipoHint">Both ticked: shows the best public <em>and</em> the '
     'best private one in each state. Only one: the best of that type per state.</p>'),

    # --------------------------------------------------------- filtros do TOP
    ("<h3>🔍 Buscar por sigla da IES</h3>", "<h3>🔍 Search by institution acronym</h3>"),
    ('id="tSearchEnabled" style="margin-right:6px;accent-color:var(--roxo);"> Filtrar por sigla</label>',
     'id="tSearchEnabled" style="margin-right:6px;accent-color:var(--roxo);"> Filter by acronym</label>'),
    ('placeholder="ex: UNB, UF, IF"', 'placeholder="e.g.: UNB, UF, IF"'),
    ('<p class="hint">Busca parcial: "UF" encontra UFMT, UFRJ, etc.</p>',
     '<p class="hint">Partial match: "UF" finds UFMT, UFRJ, and so on.</p>'),

    ("<h3>Região</h3>", "<h3>Region</h3>"),
    ('value="N" checked style="margin-right:6px;accent-color:var(--roxo);"> Norte</label>',
     'value="N" checked style="margin-right:6px;accent-color:var(--roxo);"> North</label>'),
    ('value="NE" checked style="margin-right:6px;accent-color:var(--roxo);"> Nordeste</label>',
     'value="NE" checked style="margin-right:6px;accent-color:var(--roxo);"> Northeast</label>'),
    ('value="CO" checked style="margin-right:6px;accent-color:var(--roxo);"> Centro-Oeste</label>',
     'value="CO" checked style="margin-right:6px;accent-color:var(--roxo);"> Central-West</label>'),
    ('value="SE" checked style="margin-right:6px;accent-color:var(--roxo);"> Sudeste</label>',
     'value="SE" checked style="margin-right:6px;accent-color:var(--roxo);"> Southeast</label>'),
    ('value="S" checked style="margin-right:6px;accent-color:var(--roxo);"> Sul</label>',
     'value="S" checked style="margin-right:6px;accent-color:var(--roxo);"> South</label>'),

    ("<h3>UF (Estado)</h3>", "<h3>State (UF)</h3>"),
    ('cursor:pointer;">Todos</button>', 'cursor:pointer;">All</button>'),
    ('cursor:pointer;">Nenhum</button>', 'cursor:pointer;">None</button>'),
    ('<p class="hint">Padrão: todas as UFs com cursos marcadas.</p>',
     '<p class="hint">By default, every state that offers the programme is ticked.</p>'),

    ('<h3 style="color:#D4AF37;border-bottom-color:#D4AF37;">🏆 Modos TOP</h3>',
     '<h3 style="color:#D4AF37;border-bottom-color:#D4AF37;">🏆 TOP modes</h3>'),
    ("Escolha a grande área e o curso, ajuste (opcional) os filtros de <strong>sigla</strong>, "
     "<strong>região</strong> e <strong>UF</strong> e clique no relatório desejado. A ordenação "
     "é sempre por <strong>CPC → ENADE → IDD</strong>.",
     "Choose the broad field and the programme, optionally adjust the <strong>acronym</strong>, "
     "<strong>region</strong> and <strong>state</strong> filters, then click the report you "
     "want. Ordering is always by <strong>CPC → ENADE → IDD</strong>."),
    ("<li><strong>TOP 10 / TOP 10 mais baixas</strong>: os 10 cursos do país pelo CPC "
     "<em>contínuo</em> (não pela nota 1–5). Um curso nota 4 de uma UF pode não entrar se "
     "houver 10+ com CPC maior.</li>",
     "<li><strong>TOP 10 / bottom 10</strong>: the 10 programmes in the country by "
     "<em>continuous</em> CPC (not by the 1–5 band). A band-4 programme in one state may not "
     "make the list if 10 or more have a higher CPC.</li>"),
    ("<li><strong>TOP 27 / TOP 27 mais baixas</strong>: 1 curso (melhor/pior) por estado — "
     "use este para ver o curso de uma UF específica.</li>",
     "<li><strong>TOP 27 / bottom 27</strong>: one programme (best/worst) per state — use "
     "this to see the programme in a particular state.</li>"),

    # ----------------------------------------------------------------- botoes
    ('<button id="btnCompare" class="btn btn-main" disabled>Comparar</button>',
     '<button id="btnCompare" class="btn btn-main" disabled>Compare</button>'),
    ('style="background:#D4AF37;">🏆 TOP 10 melhores do país</button>',
     'style="background:#D4AF37;">🏆 TOP 10 best in the country</button>'),
    ('style="background:#B8860B;">🗺️ TOP 27 — melhor por estado</button>',
     'style="background:#B8860B;">🗺️ TOP 27 — best per state</button>'),
    ('style="background:#C0392B;">🔻 TOP menores notas do país</button>',
     'style="background:#C0392B;">🔻 TOP lowest scores in the country</button>'),
    ('style="background:#922B21;">🔻 TOP 27 — menores notas por UF</button>',
     'style="background:#922B21;">🔻 TOP 27 — lowest per state</button>'),
    ('<button id="btnReset" class="btn btn-reset">Limpar seleção</button>',
     '<button id="btnReset" class="btn btn-reset">Clear selection</button>'),
    ('title="Pedir um ajuste, apontar um dado errado ou sugerir uma melhoria">💡 Sugerir melhoria</button>',
     'title="Ask for a change, report wrong data or suggest an improvement">💡 Suggest an improvement</button>'),

    # ------------------------------------------------------------ tela inicial
    # Esta tela existe DUAS vezes no arquivo (o modo TOP reconstroi o estado
    # vazio com o mesmo texto); as duas sao traduzidas.
    ('<h2 style="color:var(--roxo);margin-bottom:8px;">Comparador Especial de Cursos</h2>',
     '<h2 style="color:var(--roxo);margin-bottom:8px;">Special Programme Comparator</h2>', 2),
    ("<p>Compare o <strong>mesmo curso</strong> em até <strong>10 Unidades da Federação</strong> "
     "diferentes.</p>",
     "<p>Compare the <strong>same programme</strong> across up to <strong>10 different "
     "states</strong>.</p>", 2),
    ("O app seleciona automaticamente o <strong>melhor curso</strong> (por CPC, ENADE e IDD) "
     "de cada UF dentro dos filtros escolhidos.</p>",
     "The app automatically picks the <strong>best programme</strong> (by CPC, ENADE and IDD) "
     "in each state, within the filters you choose.</p>", 2),
    ("Siga os passos 1 → 2 → 3 → 4 na barra lateral e clique em <strong>Comparar</strong>.</p>",
     "Follow steps 1 → 2 → 3 → 4 in the sidebar and click <strong>Compare</strong>.</p>", 2),
]

# --------------------------------------------------------------------------
# Comparador — strings do JavaScript.
# Nenhuma traducao daqui usa apostrofe: estas strings vivem entre aspas
# simples no JS e uma apostrofe fecharia a string, matando a pagina inteira.
# --------------------------------------------------------------------------
COMPARADOR += [
    ("${m.icon} ${m.label} (${m.n_cursos.toLocaleString('pt-BR')} cursos)",
     "${m.icon} ${m.label} (${m.n_cursos.toLocaleString('en-US')} programmes)"),
    ("'Erro ao carregar metadata: '", "'Failed to load metadata: '"),
    ("'<option value=\"\">— escolha o curso —</option>'",
     "'<option value=\"\">— choose the programme —</option>'"),
    ("'<option value=\"\">— selecione a grande área —</option>'",
     "'<option value=\"\">— select the broad field —</option>'"),
    ('title="Sem cursos disponíveis para ${area}"',
     'title="No programmes available for ${area}"', 2),
    ("`Máximo ${MAX_UFS} UFs — nem todos os estados da região foram marcados`",
     "`At most ${MAX_UFS} states — not every state in the region was ticked`"),
    ("`Máximo ${MAX_UFS} UFs por comparação`",
     "`At most ${MAX_UFS} states per comparison`"),
    ("'Todas as UFs com oferta estão marcadas: no máximo um curso por estado.'",
     "'Every state that offers it is ticked: at most one programme per state.'"),
    ("'Só parte das UFs está marcada: os 27 do recorte, podendo repetir estado.'",
     "'Only some states are ticked: the 27 of the selection, states may repeat.'"),
    ("'🗺️ TOP 27 — melhores no recorte'", "'🗺️ TOP 27 — best in the selection'"),
    ("'🔻 TOP 27 — menores notas no recorte'", "'🔻 TOP 27 — lowest in the selection'"),
    ("'Selecione grande área e curso'", "'Select a broad field and a programme'", 2),
    ("'Selecione ao menos um tipo de IES (Pública/Privada)'",
     "'Select at least one institution type (public/private)'", 3),
    ("'Erro ao filtrar: '", "'Filtering error: '"),
    ("'Nenhum curso encontrado com os filtros atuais (tipo/sigla/região/UF)'",
     "'No programme found with the current filters (type/acronym/region/state)'"),
    ("'Erro ao renderizar: '", "'Rendering error: '", 2),
    ("'com as menores notas'", "'with the lowest scores'", 3),
    ("'mais bem avaliados'", "'best rated'", 3),
    ("`TOP ${picks.length} — Menores notas por UF (uma por estado)`",
     "`TOP ${picks.length} — Lowest scores by state (one per state)`"),
    ("`TOP ${picks.length} — Melhor curso por estado (um por UF)`",
     "`TOP ${picks.length} — Best programme per state (one per state)`"),
    ("`TOP ${picks.length} — Cursos ${qual} em ${nUfs} UF(s) selecionada(s)`",
     "`TOP ${picks.length} — Programmes ${qual} in ${nUfs} selected state(s)`"),
    ("`TOP ${picks.length} — Cursos com as menores notas`",
     "`TOP ${picks.length} — Programmes with the lowest scores`"),
    ("`TOP ${picks.length} — Cursos mais bem avaliados`",
     "`TOP ${picks.length} — Best rated programmes`"),
    ("' (nacional)'", "' (nationwide)'", 2),
    ("` em ${nUfs} UF(s)`", "` in ${nUfs} state(s)`", 2),
    ("'todas as regiões'", "'all regions'"),
    ("'regiões: '", "'regions: '"),
    ("'todas as UFs'", "'all states'"),
    ("`${filt.ufs.length} UF(s)`", "`${filt.ufs.length} state(s)`"),
    ("` · sigla contém \"${filt.searchTerm}\"`", "` · acronym contains \"${filt.searchTerm}\"`"),
    ("'somente públicas'", "'public only'"),
    ("'somente privadas'", "'private only'"),
    ("'públicas e privadas'", "'public and private'"),
    ("'ordenação ascendente por CPC → ENADE → IDD (mais baixas primeiro)'",
     "'ascending order by CPC → ENADE → IDD (lowest first)'"),
    ("'ordenação por CPC → ENADE → IDD (melhores primeiro)'",
     "'ordered by CPC → ENADE → IDD (best first)'"),
    ("'em todo o país'", "'across the whole country'"),
    ("`nas ${nUfs} UF(s) selecionada(s)`", "`in the ${nUfs} selected state(s)`"),
    ("'com os menores'", "'with the lowest'"),
    ("'com os maiores'", "'with the highest'"),
    ("'a menor nota'", "'the lowest score'", 3),
    ("'o melhor curso'", "'the best programme'", 3),
    ("'entre as menores notas'", "'among the lowest scores'"),
    ("'entre os melhores'", "'among the best'"),
    ("'Selecione pelo menos 2 UFs'", "'Select at least 2 states'"),
    ("'Erro ao selecionar cursos: '", "'Error while selecting programmes: '"),
    ("`Nenhum curso encontrado para \"${area}\" em nenhuma UF`",
     "`No programme found for \"${area}\" in any state`"),
    ("`Nenhum curso encontrado com os filtros (UFs sem dados: ${missing.join(', ')})`",
     "`No programme found with these filters (states without data: ${missing.join(', ')})`"),
    ("'Seleção limpa'", "'Selection cleared'"),
    ("'Erro ao carregar dados: '", "'Failed to load data: '"),

    # avisos e rotulos de grafico/tabela
    ('<div class="warn-box">ℹ️ Os cursos foram avaliados em ciclos ENADE diferentes: '
     '<strong>${years.filter(y=>y!=null).sort().join(\', \')}</strong>. A comparação direta '
     'deve considerar essa diferença temporal.</div>',
     '<div class="warn-box">ℹ️ These programmes were assessed in different ENADE cycles: '
     '<strong>${years.filter(y=>y!=null).sort().join(\', \')}</strong>. Direct comparison '
     'should take that time gap into account.</div>'),
    ('<div class="warn-box">ℹ️ Os cursos foram avaliados em ciclos ENADE diferentes: '
     '<strong>${years.sort().join(\', \')}</strong>. A comparação direta deve considerar '
     'essa diferença temporal.</div>',
     '<div class="warn-box">ℹ️ These programmes were assessed in different ENADE cycles: '
     '<strong>${years.sort().join(\', \')}</strong>. Direct comparison should take that time '
     'gap into account.</div>'),
    ('<div class="warn-box">⚠️ Nenhum curso encontrado para as UFs: <strong>${missing.join(\', \')}'
     '</strong> com os filtros atuais. Tente reduzir as faixas mínimas.</div>',
     '<div class="warn-box">⚠️ No programme found for these states: <strong>${missing.join(\', \')}'
     '</strong> with the current filters. Try lowering the minimum bands.</div>'),
    ('<div class="warn-box">ℹ️ ${27 - missing.length} UFs tinham cursos disponíveis (de 27 '
     'totais). Outras UFs não oferecem esse curso.</div>',
     '<div class="warn-box">ℹ️ ${27 - missing.length} states had programmes available (out of '
     '27). The other states do not offer this programme.</div>'),
    ('title="Código e-MEC da IES e do curso, como divulgados pelo INEP"',
     'title="e-MEC code of the institution and of the programme, as published by INEP"', 2),
    ('title="Códigos e-MEC vigentes na inscrição do ENADE ${c.y}"',
     'title="e-MEC codes in force at ENADE ${c.y} registration"', 2),
    ("${pub?'Pública':'Privada'}", "${pub?'Public':'Private'}", 2),
    ("`TOP ${picks.length} Nacional — ${gaMeta.label}`",
     "`TOP ${picks.length} nationwide — ${gaMeta.label}`"),
    ("' · um por UF, varredura nacional das 27 unidades da federação'",
     "' · one per state, nationwide sweep of all 27 states'"),
    ("` · faixas mínimas: CPC≥${thresholds.cpcMin}, ENADE≥${thresholds.enadeMin}, "
     "IDD≥${thresholds.iddMin}`",
     "` · minimum bands: CPC≥${thresholds.cpcMin}, ENADE≥${thresholds.enadeMin}, "
     "IDD≥${thresholds.iddMin}`"),
    ("'IDD (cont)'", "'IDD (cont.)'"),
    ("'ENADE (cont)'", "'ENADE (cont.)'"),
    ("'CPC (cont)'", "'CPC (cont.)'"),
    ("`IES: ${c.ie || '—'}`", "`Institution: ${c.ie || '—'}`"),
    ("`Município: ${c.mu || '—'}`", "`Municipality: ${c.mu || '—'}`"),
    ("`${c._partial ? 'Faixa ENADE (sem CPC)' : 'Faixa CPC'}: ${c.pf || '—'}`",
     "`${c._partial ? 'ENADE band (no CPC)' : 'CPC band'}: ${c.pf || '—'}`"),
    ('title="Faixa ENADE: ciclo ${c.y} sem CPC"', 'title="ENADE band: the ${c.y} cycle has no CPC"'),
    ("`Categoria: ${c.ct || '—'}`", "`Type: ${c.ct || '—'}`"),
    ("`Comparativo: ${area}`", "`Comparison: ${area}`"),
    ("'⚠ Ciclos ENADE diferentes entre os cursos — veja legenda abaixo do gráfico'",
     "'⚠ Different ENADE cycles across programmes — see the note below the chart'"),
    ("'Curso (SIGLA / UF / ano de avaliação)'",
     "'Programme (ACRONYM / state / assessment year)'"),
    ("'Pontuação acumulada (CPC + ENADE + IDD)'",
     "'Cumulative score (CPC + ENADE + IDD)'"),
    ("'MAPA-GR — TOP Cursos (melhores / mais baixas)'",
     "'MAPA-GR — TOP programmes (best / lowest)'"),
    ("'<span>MAPA-GR</span> — 🏆 TOP Cursos — melhores e mais baixas'",
     "'<span>MAPA-GR</span> — 🏆 TOP programmes — best and lowest'"),
    ("'Tipo de IES'", "'Institution type'"),
    ("'Ambas marcadas: ranking com todas as IES. Só uma: TOP apenas entre instituições daquele tipo.'",
     "'Both ticked: ranking with every institution. Only one: TOP among institutions of that type only.'"),
]


# ==========================================================================
# Comparador — BLOCOS GRANDES de HTML dentro de template literal do JS.
#
# Ficam numa lista propria porque tem de ser aplicados ANTES das strings
# curtas: varios destes blocos CONTEM os ternarios curtos (`${worst ? 'com os
# menores' : ...}`) que a lista de cima traduz. Se as curtas fossem primeiro, a
# chave do bloco grande nao existiria mais e o gerador pararia.
#
# Por isso os ternarios aparecem INTACTOS dos dois lados de cada par aqui: sao
# strings JS independentes, traduzidas depois pelas entradas curtas.
# ==========================================================================
_BLOCOS_COMPARADOR = [

    # tela inicial do modo TOP
    ('<h2 style="color:#D4AF37;margin-bottom:8px;">TOP Cursos — melhores e mais baixas</h2>\n'
     '    <p>Gere o ranking dos cursos do Brasil para o curso escolhido, ordenado por '
     '<strong>CPC → ENADE → IDD</strong>.</p>\n'
     '    <p style="margin-top:12px;font-size:12px;">\n'
     '        <strong>🏆 TOP 10</strong> / <strong>🔻 TOP 10 mais baixas</strong>: os 10 cursos do país.<br>\n'
     '        <strong>🗺️ TOP 27</strong> / <strong>🔻 TOP 27 mais baixas</strong>: 1 curso (melhor/pior) por estado.\n'
     '    </p>\n'
     '    <p style="margin-top:8px;font-size:12px;">Escolha a <strong>grande área</strong> e o '
     '<strong>curso</strong>; ajuste (opcional) os filtros de <strong>sigla</strong>, '
     '<strong>região</strong> e <strong>UF</strong> — por padrão todos marcados = país inteiro.</p>',

     '<h2 style="color:#D4AF37;margin-bottom:8px;">TOP programmes — best and lowest</h2>\n'
     '    <p>Generate the nationwide ranking for the chosen programme, ordered by '
     '<strong>CPC → ENADE → IDD</strong>.</p>\n'
     '    <p style="margin-top:12px;font-size:12px;">\n'
     '        <strong>🏆 TOP 10</strong> / <strong>🔻 bottom 10</strong>: the 10 programmes in the country.<br>\n'
     '        <strong>🗺️ TOP 27</strong> / <strong>🔻 bottom 27</strong>: one programme (best/worst) per state.\n'
     '    </p>\n'
     '    <p style="margin-top:8px;font-size:12px;">Choose the <strong>broad field</strong> and the '
     '<strong>programme</strong>; optionally adjust the <strong>acronym</strong>, '
     '<strong>region</strong> and <strong>state</strong> filters — everything ticked, the default, '
     'means the whole country.</p>'),

    # aviso de cobertura no seletor de UFs
    ('<strong>${ufsComCursos.size} de ${TODAS_UFS.length} UFs</strong> ofertam este curso.\n'
     '            As <strong>${semOferta}</strong> sem oferta aparecem esmaecidas e não podem ser marcadas —\n'
     '            por isso o <strong>TOP 27 “por estado”</strong> devolve, no máximo,\n'
     '            <strong>${ufsComCursos.size} linha(s)</strong>.',
     '<strong>${ufsComCursos.size} of ${TODAS_UFS.length} states</strong> offer this programme.\n'
     '            The <strong>${semOferta}</strong> that do not are greyed out and cannot be ticked —\n'
     '            which is why the <strong>“per state” TOP 27</strong> returns at most\n'
     '            <strong>${ufsComCursos.size} row(s)</strong>.'),

    # caixa 1: TOP N nacional
    ("ℹ️ <strong>Como é definido este TOP ${N}:</strong> são os ${picks.length} cursos "
     "${worst ? 'com os menores' : 'com os maiores'} valores\n"
     "            <strong>contínuos</strong> de CPC → ENADE → IDD ${escopoTxt}${(filt.tipos && "
     "filt.tipos.length === 1) ? ` (${tipoTxt})` : ''},\n"
     "            independentemente da UF — <strong>pode haver mais de um curso do mesmo estado</strong>.\n"
     "            A classificação usa o <strong>valor contínuo</strong>, não a faixa/nota (1–5):\n"
     "            um curso com <strong>nota 4</strong> pode ficar de fora se houver ao menos ${N} outros com CPC contínuo\n"
     "            ${worst ? 'menor' : 'maior'} — inclusive outros também com nota 4 ou 5.\n"
     "            Para ver ${worst ? 'a menor nota' : 'o melhor curso'} de <strong>cada estado</strong>, "
     "marque <strong>todas as UFs</strong> e use o <strong>TOP 27</strong>.",

     "ℹ️ <strong>How this TOP ${N} is defined:</strong> these are the ${picks.length} programmes "
     "${worst ? 'com os menores' : 'com os maiores'} \n"
     "            <strong>continuous</strong> CPC → ENADE → IDD values ${escopoTxt}${(filt.tipos && "
     "filt.tipos.length === 1) ? ` (${tipoTxt})` : ''},\n"
     "            regardless of state — <strong>the same state may appear more than once</strong>.\n"
     "            The ranking uses the <strong>continuous value</strong>, not the 1–5 band:\n"
     "            a <strong>band-4</strong> programme may be left out if at least ${N} others have a "
     "${worst ? 'menor' : 'maior'} continuous CPC — including others also in band 4 or 5.\n"
     "            To see ${worst ? 'a menor nota' : 'o melhor curso'} in <strong>each state</strong>, "
     "tick <strong>every state</strong> and use the <strong>TOP 27</strong>."),

    # caixa 2: TOP 27 genuinamente um por estado
    ("ℹ️ <strong>Este TOP 27 é “um por estado”:</strong> com <strong>todas as ${cob.habilitadas} "
     "UF(s) com oferta deste curso</strong>\n"
     "            selecionadas, a lista traz ${worst ? 'a menor nota' : 'o melhor curso'} de "
     "<strong>cada</strong> unidade da federação — no máximo\n"
     "            um por estado, mesmo que um mesmo estado tenha vários cursos "
     "${worst ? 'entre as menores notas' : 'entre os melhores'}.\n"
     "            ${cob.habilitadas < TODAS_UFS.length ? `<br><br><strong>Por que são ${picks.length} "
     "e não 27:</strong> este curso é ofertado\n"
     "            em <strong>${cob.habilitadas} das ${TODAS_UFS.length} UFs</strong>. As demais não têm "
     "curso a indicar, então não entram\n"
     "            na lista — o resultado não está truncado.` : ''}\n"
     "            <br><br>\n"
     "            <strong>Se você desmarcar qualquer UF, esta opção muda de significado:</strong> "
     "passa a listar os\n"
     "            <strong>27 cursos ${worst ? 'com as menores notas' : 'mais bem avaliados'} dentre as "
     "UFs marcadas</strong>, e aí\n"
     "            <strong>pode haver mais de um curso do mesmo estado</strong>.",

     "ℹ️ <strong>This TOP 27 really is “one per state”:</strong> with <strong>all "
     "${cob.habilitadas} state(s) that offer this programme</strong>\n"
     "            selected, the list brings ${worst ? 'a menor nota' : 'o melhor curso'} of "
     "<strong>each</strong> state — at most\n"
     "            one per state, even where a single state has several programmes "
     "${worst ? 'entre as menores notas' : 'entre os melhores'}.\n"
     "            ${cob.habilitadas < TODAS_UFS.length ? `<br><br><strong>Why ${picks.length} and not "
     "27:</strong> this programme is offered\n"
     "            in <strong>${cob.habilitadas} of the ${TODAS_UFS.length} states</strong>. The others "
     "have nothing to contribute, so they are\n"
     "            not on the list — the result is not truncated.` : ''}\n"
     "            <br><br>\n"
     "            <strong>Untick any state and this option changes meaning:</strong> it then lists the\n"
     "            <strong>27 programmes ${worst ? 'com as menores notas' : 'mais bem avaliados'} among "
     "the ticked states</strong>, and then\n"
     "            <strong>the same state may appear more than once</strong>."),

    # caixa 3: TOP 27 que NAO e um por estado
    ("ℹ️ <strong>Atenção — este TOP 27 NÃO é “um por estado”:</strong> como <strong>${nUfs} de "
     "${cob.habilitadas} UF(s)</strong>\n"
     "            com oferta estão selecionadas, a lista traz até <strong>27 cursos "
     "${worst ? 'com as menores notas' : 'mais bem avaliados'} dentre essas UFs</strong>,\n"
     "            e <strong>pode haver mais de um curso do mesmo estado</strong> — inclusive todos de "
     "um só, se for lá que estão.\n"
     "            ${picks.length < N ? `<br><br><strong>São ${picks.length} e não 27</strong> porque "
     "esse é o total de cursos no recorte:\n"
     "            as ${nUfs} UF(s) selecionadas têm ${filt.cursos.length} curso(s) com CPC contínuo.` : ''}\n"
     "            <br><br>\n"
     "            Para obter ${worst ? 'a menor nota' : 'o melhor curso'} de <strong>cada</strong> "
     "estado, <strong>marque todas as UFs</strong>\n"
     "            (botão “Todos” no filtro de UF): aí o TOP 27 devolve no máximo um curso por unidade "
     "da federação.",

     "ℹ️ <strong>Careful — this TOP 27 is NOT “one per state”:</strong> since <strong>${nUfs} of "
     "${cob.habilitadas} state(s)</strong>\n"
     "            that offer it are selected, the list brings up to <strong>27 programmes "
     "${worst ? 'com as menores notas' : 'mais bem avaliados'} among those states</strong>,\n"
     "            and <strong>the same state may appear more than once</strong> — all of them from a "
     "single state, if that is where they are.\n"
     "            ${picks.length < N ? `<br><br><strong>There are ${picks.length} and not 27</strong> "
     "because that is the total in the selection:\n"
     "            the ${nUfs} selected state(s) have ${filt.cursos.length} programme(s) with a "
     "continuous CPC.` : ''}\n"
     "            <br><br>\n"
     "            To get ${worst ? 'a menor nota' : 'o melhor curso'} in <strong>each</strong> state, "
     "<strong>tick every state</strong>\n"
     "            (the “All” button in the state filter): the TOP 27 then returns at most one "
     "programme per state."),

    # tabelas e detalhes (dois blocos gemeos: modo TOP e modo comparacao)
    ("<h2>Tabela de indicadores\n            <small>Todos os 8 componentes do CPC por curso</small>",
     "<h2>Indicator table\n            <small>All 8 CPC components for each programme</small>", 2),
    ("<h2>Detalhes das Instituições\n            <small>Informações institucionais de cada curso "
     "ranqueado</small>",
     "<h2>Institution details\n            <small>Institutional information for each ranked "
     "programme</small>"),
    ("<h2>Detalhes das Instituições\n            <small>Informações institucionais de cada curso "
     "comparado</small>",
     "<h2>Institution details\n            <small>Institutional information for each compared "
     "programme</small>"),
    ("f = faixa (1-5). Tipo: Pública (Federal/Estadual/Municipal) ou Privada (demais categorias). "
     "%Dr/Ms/Regime/Infra/Org.Ped são notas padronizadas do CPC. <sup>E</sup> = faixa ENADE, de ciclo sem CPC; ENADE com % = concluintes no padrão ou acima (modelo novo).",
     "f = band (1-5). Type: public (federal/state/municipal) or private (all other categories). "
     "%Dr/Ms/Contract/Infra/Teach.org are standardised CPC component scores. <sup>E</sup> = ENADE band, from a cycle with no CPC; ENADE with % = graduates at or above the standard (new model).", 2),
    ("Código e-MEC da IES: ${c.ci != null ? c.ci : 'n/d'}", "e-MEC institution code: ${c.ci != null ? c.ci : 'n/d'}", 2),
    ("Código e-MEC do curso: ${c.cc != null ? c.cc : 'n/d'}", "e-MEC programme code: ${c.cc != null ? c.cc : 'n/d'}", 2),
    ("Ano da avaliação: ${c.y || 'n/d'}", "Assessment year: ${c.y || 'n/d'}", 2),
    ("Ano de fundação: n/d", "Year founded: n/a"),
]

_BLOCOS_COMPARADOR += [
    # cabecalho do cartao de resultados
    ("<small>Curso: <strong>${area}</strong> · ${gaMeta.label}</small>",
     "<small>Programme: <strong>${area}</strong> · ${gaMeta.label}</small>"),
    ("${picks.length} de ${filt.cursos.length} curso(s) no recorte · ${ordTxt}\n"
     "            <br>Filtros: ${tipoTxt} · ${regTxt} · ${ufTxt}${sigTxt}",
     "${picks.length} of ${filt.cursos.length} programme(s) in the selection · ${ordTxt}\n"
     "            <br>Filters: ${tipoTxt} · ${regTxt} · ${ufTxt}${sigTxt}"),
]

COMPARADOR = _BLOCOS_COMPARADOR + COMPARADOR


# ==========================================================================
# estatisticas.html
#
# Esta pagina escreve acentos de duas formas: ENTIDADES no HTML (&#237;) e
# ESCAPES no JS (á). As chaves abaixo reproduzem a forma exata de cada
# lugar — por isso varias sao r"..." (string crua), para que o \u chegue
# literal ao arquivo em vez de virar o caractere.
# ==========================================================================
ESTATISTICAS = [
    # nomes das regioes nos graficos, tabelas e relatorios (v2.10.4)
    ("const REGIAO_LABELS = { N:'Norte', NE:'Nordeste', CO:'Centro-Oeste', SE:'Sudeste', S:'Sul' };",
     "const REGIAO_LABELS = { N:'North', NE:'Northeast', CO:'Central-West', SE:'Southeast', S:'South' };"),

    # ------------------------------------------------------------------ <head>
    ("<title>MAPA-GR — Estatísticas da Graduação Brasileira</title>",
     "<title>MAPA-GR — Statistics of Brazilian Undergraduate Education</title>"),
    ('content="Estatísticas descritivas da graduação brasileira a partir dos indicadores '
     'SINAES/INEP (CPC, ENADE, IDD, IGC): distribuições por grande área, UF e organização '
     'acadêmica.">',
     'content="Descriptive statistics of Brazilian undergraduate education from the SINAES/INEP '
     'indicators (CPC, ENADE, IDD, IGC): distributions by broad field, state and academic '
     'organisation.">', 3),
    ('<meta property="og:title" content="MAPA-GR — Estatísticas da Graduação Brasileira">',
     '<meta property="og:title" content="MAPA-GR — Statistics of Brazilian Undergraduate '
     'Education">'),

    # --------------------------------------------------------------- cabecalho
    ('aria-label="Abrir filtros">&#9776;</button>', 'aria-label="Open filters">&#9776;</button>'),
    ("<h1><span>MAPA-GR</span> &#8212; Estat&#237;sticas da Gradua&#231;&#227;o Brasileira</h1>",
     "<h1><span>MAPA-GR</span> &#8212; Statistics of Brazilian Undergraduate Education</h1>"),
    ("            &#8592; Voltar\n", "            &#8592; Back\n"),

    # ------------------------------------------------------------ barra lateral
    ("<h3>&#128202; Filtros de Estat&#237;sticas</h3>", "<h3>&#128202; Statistics filters</h3>"),
    ("Selecione os filtros e clique <strong>Atualizar</strong> para gerar os gr&#225;ficos.</p>",
     "Choose the filters and click <strong>Update</strong> to build the charts.</p>"),
    ("<h3>Grande &#193;rea</h3>", "<h3>Broad field</h3>"),
    ("<h3>Ciclo ENADE</h3>", "<h3>ENADE cycle</h3>"),
    ("<h3>Regi&#227;o</h3>", "<h3>Region</h3>"),
    ('value="N" checked> Norte</label>', 'value="N" checked> North</label>'),
    ('value="NE" checked> Nordeste</label>', 'value="NE" checked> Northeast</label>'),
    ('value="CO" checked> Centro-Oeste</label>', 'value="CO" checked> Central-West</label>'),
    ('value="SE" checked> Sudeste</label>', 'value="SE" checked> Southeast</label>'),
    ('value="S" checked> Sul</label>', 'value="S" checked> South</label>'),
    ("<h3>Tipo de IES</h3>", "<h3>Institution type</h3>"),
    ('value="pub" checked> P&#250;blica</label>', 'value="pub" checked> Public</label>'),
    ('value="priv" checked> Privada</label>', 'value="priv" checked> Private</label>'),
    ("P&#250;blica = Federal/Estadual/Municipal. Privada = demais categorias (c/ e s/ fins, "
     "Comunit&#225;ria/Confessional, Especial).</p>",
     "Public = federal/state/municipal. Private = all other categories (for- and non-profit, "
     "community/confessional, special).</p>"),
    ("<h3>UF (Estado)</h3>", "<h3>State (UF)</h3>"),
    ('cursor:pointer;">Todos</button>', 'cursor:pointer;">All</button>', 2),
    ('cursor:pointer;">Nenhum</button>', 'cursor:pointer;">None</button>', 2),
    ("<h3>&#128269; Buscar por sigla da IES</h3>", "<h3>&#128269; Search by institution acronym</h3>"),
    ('<label><input type="checkbox" id="searchEnabled"> Filtrar por sigla</label>',
     '<label><input type="checkbox" id="searchEnabled"> Filter by acronym</label>'),
    ('placeholder="ex: UNB, UFRJ, USP"', 'placeholder="e.g.: UNB, UFRJ, USP"'),
    ('Busca parcial: "UF" encontra UFMT, UFRJ, etc.</p>',
     'Partial match: "UF" finds UFMT, UFRJ, and so on.</p>'),
    ('onclick="atualizar()">Atualizar Estat&#237;sticas</button>',
     'onclick="atualizar()">Update statistics</button>'),
    ('onclick="marcarTodos()">Marcar todos</button>', 'onclick="marcarTodos()">Select all</button>'),
    ('onclick="desmarcarTodos()">Desmarcar todos</button>',
     'onclick="desmarcarTodos()">Clear all</button>'),
    ("<h3>&#128230; Exportar</h3>", "<h3>&#128230; Export</h3>"),
    ('onclick="exportCSV()">Exportar CSV</button>', 'onclick="exportCSV()">Export CSV</button>'),
    ('onclick="exportReport()">Relat&#243;rio TXT</button>',
     'onclick="exportReport()">TXT report</button>'),
    ('margin-top:16px;">&#128200; Painel Principal</button>',
     'margin-top:16px;">&#128200; Main panel</button>'),
    ('margin-top:4px;">? Ajuda / Documenta&#231;&#227;o</button>',
     'margin-top:4px;">? Help / Documentation</button>'),
    ('title="Pedir um ajuste, apontar um dado errado ou sugerir uma melhoria">&#128161; '
     'Sugerir melhoria</button>',
     'title="Ask for a change, report wrong data or suggest an improvement">&#128161; '
     'Suggest an improvement</button>'),
    ('<p id="loadingMsg">Carregando todos os datasets...</p>',
     '<p id="loadingMsg">Loading all datasets...</p>'),

    # ------------------------------------------------------------ JS: estado
    ("'Carregando datasets...'", "'Loading datasets...'"),
    ("'Todos os datasets carregados'", "'All datasets loaded'"),
    ("'<div class=\"card\"><h2>Nenhum dado encontrado</h2><p>Ajuste os filtros na barra "
     "lateral.</p></div>'",
     "'<div class=\"card\"><h2>No data found</h2><p>Adjust the filters in the sidebar.</p></div>'"),
    ("setStatus('Filtro vazio')", "setStatus('No results')"),
    ("'Nada a exportar'", "'Nothing to export'", 2),

    # ------------------------------------------------------- JS: visao geral
    (r"""'<div class="card"><h2>Vis\u00e3o Geral</h2>'""", r"""'<div class="card"><h2>Overview</h2>'"""),
    ("'</div><div class=\"label\">Cursos</div></div>'",
     "'</div><div class=\"label\">Programmes</div></div>'"),
    (r'''</div><div class="label">Avalia\u00e7\u00f5es</div></div>''',
     '</div><div class="label">Assessments</div></div>'),
    (r"Nas tabelas e gr\u00e1ficos abaixo, cada curso conta uma vez por ciclo em que foi avaliado.",
     "In the tables and charts below, each programme counts once per cycle in which it was assessed."),
    (r"'  Avalia\u00e7\u00f5es (curso x ciclo): '", "'  Assessments (programme x cycle): '"),
    ("'</div><div class=\"label\">UFs</div></div>'",
     "'</div><div class=\"label\">States</div></div>'"),
    ("'</div><div class=\"label\">Inscritos</div></div>'",
     "'</div><div class=\"label\">Registered</div></div>'"),
    ("'</div><div class=\"label\">Participantes</div></div>'",
     "'</div><div class=\"label\">Sat the exam</div></div>'"),
    (r"""'%</div><div class="label">Taxa Participa\u00e7\u00e3o</div></div>'""",
     r"""'%</div><div class="label">Turnout</div></div>'"""),

    # ------------------------------------------------------------- JS: abas
    (r"""onclick="switchSection(this)">Por \u00c1rea</div>""",
     r'onclick="switchSection(this)">By field</div>'),
    (r"""onclick="switchSection(this)">Por Regi\u00e3o / Estado</div>""",
     r'onclick="switchSection(this)">By region / state</div>'),
    (r'onclick="switchSection(this)">Por Ciclo</div>',
     r'onclick="switchSection(this)">By cycle</div>'),
    (r'onclick="switchSection(this)">Por IES</div>',
     r'onclick="switchSection(this)">By institution</div>'),

    # ------------------------------------------------------ JS: tipo de grafico
    (r"""\'pie\',this)">Pizza</button>""", r"""\'pie\',this)">Pie</button>""", 2),
    (r"""\'bar\',this)">Barras</button>""", r"""\'bar\',this)">Bars</button>""", 2),
    (r"""\'doughnut\',this)">Rosca</button>""", r"""\'doughnut\',this)">Doughnut</button>""", 2),

    # --------------------------------------------------- JS: titulos dos cartoes
    (r"<h2>Cursos por Grande \u00c1rea</h2>", r"<h2>Programmes by broad field</h2>"),
    (r"<h2>Alunos Inscritos por Grande \u00c1rea</h2>", r"<h2>Registered students by broad field</h2>"),
    (r"<h2>Participantes ENADE por Grande \u00c1rea</h2>", r"<h2>ENADE participants by broad field</h2>"),
    (r"<h2>Taxa de Participa\u00e7\u00e3o por Grande \u00c1rea (%)</h2>",
     r"<h2>Turnout by broad field (%)</h2>"),
    (r"<h2>Detalhamento por Grande \u00c1rea</h2>", r"<h2>Breakdown by broad field</h2>"),
    (r"<h2>Cursos por Regi\u00e3o</h2>", r"<h2>Programmes by region</h2>"),
    (r"<h2>Alunos Inscritos por Regi\u00e3o</h2>", r"<h2>Registered students by region</h2>"),
    (r"<h2>Cursos por Estado (UF)</h2>", r"<h2>Programmes by state</h2>"),
    (r"<h2>Alunos Inscritos por Estado (UF)</h2>", r"<h2>Registered students by state</h2>"),
    (r"<h2>Detalhamento por Regi\u00e3o</h2>", r"<h2>Breakdown by region</h2>"),
    (r"<h2>Detalhamento por Estado (UF)</h2>", r"<h2>Breakdown by state</h2>"),
    (r"<h2>Cursos por Ciclo ENADE</h2>", r"<h2>Programmes by ENADE cycle</h2>"),
    (r"<h2>Alunos por Ciclo ENADE</h2>", r"<h2>Students by ENADE cycle</h2>"),
    (r"<h2>Inscritos vs Participantes por Ciclo</h2>", r"<h2>Registered vs. sat, by cycle</h2>"),
    (r"<h2>Detalhamento por Ciclo</h2>", r"<h2>Breakdown by cycle</h2>"),
    (r"<h2>Top 30 IES por N\u00famero de Cursos</h2>", r"<h2>Top 30 institutions by number of programmes</h2>"),
    (r"<h2>Top 30 IES por Alunos Inscritos</h2>", r"<h2>Top 30 institutions by registered students</h2>"),
    (r"<h2>Detalhamento por IES (Top 50)</h2>", r"<h2>Breakdown by institution (top 50)</h2>"),

    # ------------------------------------------------------- JS: tabelas
    (r"<tr><th>Regi\u00e3o</th><th>Cursos</th><th>%</th><th>IES</th><th>Inscritos</th><th>%</th>"
     r"<th>Participantes</th><th>%</th></tr>",
     r"<tr><th>Region</th><th>Progr.</th><th>%</th><th>Inst.</th><th>Registered</th><th>%</th>"
     r"<th>Sat</th><th>%</th></tr>"),
    (r"<tr><th>UF</th><th>Regi\u00e3o</th><th>Cursos</th><th>%</th><th>IES</th><th>Inscritos</th>"
     r"<th>%</th><th>Participantes</th><th>%</th></tr>",
     r"<tr><th>State</th><th>Region</th><th>Progr.</th><th>%</th><th>Inst.</th><th>Registered</th>"
     r"<th>%</th><th>Sat</th><th>%</th></tr>"),
    (r"<tr><th>Ciclo</th><th>Cursos</th><th>IES</th><th>Inscritos</th><th>Participantes</th>"
     r"<th>Taxa Part.</th></tr>",
     r"<tr><th>Cycle</th><th>Progr.</th><th>Inst.</th><th>Registered</th><th>Sat</th>"
     r"<th>Turnout</th></tr>"),
    (r"<tr><th>#</th><th>Sigla</th><th>UFs</th><th>Cursos</th><th>Inscritos</th>"
     r"<th>Participantes</th><th>Taxa</th></tr>",
     r"<tr><th>#</th><th>Acronym</th><th>States</th><th>Progr.</th><th>Registered</th>"
     r"<th>Sat</th><th>Turnout</th></tr>"),

    # --------------------------------------------------- JS: rotulos de tooltip
    ("' cursos | '", "' programmes | '", 2),
    ("' inscritos'", "' registered'", 5),
    ("'Regi\\u00e3o: '", "'Region: '"),
    ("'Participantes: '", "'Sat the exam: '", 2),
    ("'Cursos: '", "'Programmes: '", 2),
    ("'IES: '", "'Institutions: '"),
    ("'UFs: '", "'States: '", 2),
]

# ------------------------------------------------------------------------
# estatisticas: o RELATORIO TXT exportado. Nao aparece na tela, mas e o que a
# pessoa leva embora — e nao tem palavra-funcao portuguesa que o detector de
# sobra pegue, entao so entra aqui se for listado a mao.
# ------------------------------------------------------------------------
ESTATISTICAS += [
    ("' \\u2014 Estat\\u00edsticas \\u2014 '", "' \\u2014 Statistics \\u2014 '"),
    ("' registros exportados em CSV'", "' records exported to CSV'"),
    ("' \\u2014 RELAT\\u00d3RIO DE ESTAT\\u00cdSTICAS'", "' \\u2014 STATISTICS REPORT'"),
    ("'  Gerado em: '", "'  Generated on: '"),
    ("'FILTROS APLICADOS:'", "'FILTERS APPLIED:'"),
    ("'  Grandes \\u00c1reas: '", "'  Broad fields: '"),
    ("'  Ciclos: '", "'  Cycles: '"),
    ("'  Regi\\u00f5es: '", "'  Regions: '"),
    ("' (todas)'", "' (all)'"),
    ("'  Tipo de IES: '", "'  Institution type: '"),
    # aqui o acento vem literal, nao escapado — o arquivo mistura as duas formas
    ("'Pública e Privada'", "'Public and private'"),
    ("t === 'pub' ? 'Pública' : 'Privada'", "t === 'pub' ? 'Public' : 'Private'"),
    ("'  Busca por sigla: \"'", "'  Acronym search: \"'"),
    ("'TOTAIS GERAIS:'", "'OVERALL TOTALS:'"),
    ("'  Cursos: '", "'  Programmes: '"),
    ("'  IES distintas: '", "'  Distinct institutions: '"),
    ("'  Alunos inscritos: '", "'  Students registered: '"),
    ("'  Participantes ENADE: '", "'  ENADE participants: '"),
    ("'  Taxa de participa\\u00e7\\u00e3o: '", "'  Turnout: '"),
    ("'POR GRANDE \\u00c1REA:'", "'BY BROAD FIELD:'"),
    ("'POR REGI\\u00c3O:'", "'BY REGION:'"),
    ("'TOP 10 ESTADOS POR CURSOS:'", "'TOP 10 STATES BY PROGRAMMES:'"),
    ("'TOP 10 IES POR CURSOS:'", "'TOP 10 INSTITUTIONS BY PROGRAMMES:'"),
    ("'POR CICLO ENADE:'", "'BY ENADE CYCLE:'"),
    ("'Fonte: INEP \\u2014 Indicadores de Qualidade da Educa\\u00e7\\u00e3o Superior'",
     "'Source: INEP \\u2014 Higher Education Quality Indicators'"),
    ("'Relat\\u00f3rio salvo: '", "'Report saved: '"),
]


# ==========================================================================
# censo.html — Censo da Educacao Superior.
# Mesma mistura de formas de acento da pagina de estatisticas: entidade no
# HTML, escape \u ou literal no JS. As chaves abaixo foram conferidas contra o
# arquivo uma a uma pela contagem.
# ==========================================================================
CENSO = [
    ("Chart.defaults.locale = 'pt-BR';", "Chart.defaults.locale = 'en-US';"),
    # nomes das regioes nos graficos, tabelas e relatorios (v2.10.4)
    ("const REGIAO_LABEL = { N:'Norte', NE:'Nordeste', CO:'Centro-Oeste', SE:'Sudeste', S:'Sul', EX:'Exterior' };",
     "const REGIAO_LABEL = { N:'North', NE:'Northeast', CO:'Central-West', SE:'Southeast', S:'South', EX:'Abroad' };"),
    # ------------------------------------------------------------------ <head>
    ("<title>MAPA-GR — Censo da Educação Superior 2017-2025</title>",
     "<title>MAPA-GR — Higher Education Census 2017-2025</title>"),

    # --------------------------------------------------------------- cabecalho
    ('aria-label="Abrir filtros">&#9776;</button>', 'aria-label="Open filters">&#9776;</button>'),
    ("<h1><span>MAPA-GR</span> &#8212; Censo da Educa&#231;&#227;o Superior 2017-2025</h1>",
     "<h1><span>MAPA-GR</span> &#8212; Higher Education Census 2017-2025</h1>"),
    ("            &#8592; Voltar\n", "            &#8592; Back\n"),

    # ------------------------------------------------------------ barra lateral
    ("<h3>&#128196; Censo INEP</h3>", "<h3>&#128196; INEP Census</h3>"),
    ("Fonte: <strong>Portal INEP &#8212; Microdados do Censo da Educa&#231;&#227;o Superior</strong> "
     "(2017, 2021, 2022, 2023, 2024, 2025). Agregados nacionais, por regi&#227;o, UF, &#225;rea e IES.</p>",
     "Source: <strong>INEP portal &#8212; Higher Education Census microdata</strong> "
     "(2017, 2021, 2022, 2023, 2024, 2025). Aggregated nationally and by region, state, field and "
     "institution.</p>"),
    ("Em 2025 o INEP passou a publicar os recortes (sexo, cor/ra&#231;a, idade, FIES, PROUNI, cotas, PcD) "
     "com supress&#227;o de c&#233;lulas de at&#233; 3 alunos por local de oferta (LGPD). Os totais de cada "
     "curso s&#227;o exatos; s&#243; a reparti&#231;&#227;o por UF da parte suprimida &#233; estimada pela "
     "propor&#231;&#227;o de matr&#237;culas. A modalidade semipresencial existe a partir de 2025.</p>",
     "From 2025 on, INEP publishes the breakdowns (sex, race, age, FIES, PROUNI, quotas, disability) "
     "with cells of up to 3 students per teaching site suppressed (data-protection law). Each "
     "programme's totals are exact; only the state-level split of the suppressed part is estimated "
     "from the share of enrolments. The blended (semi-presential) mode exists from 2025 on.</p>"),
    ("<h3>Ano de refer&#234;ncia</h3>", "<h3>Reference year</h3>"),
    ('value="2025" checked> 2025 (mais recente)</label>',
     'value="2025" checked> 2025 (most recent)</label>'),
    ("Na aba <em>Evolu&#231;&#227;o</em> todos os anos s&#227;o exibidos simultaneamente. Os Censos de 2018, 2019 e 2020 n&#227;o est&#227;o no MAPA-GR: entre 2017 e 2021 a linha dos gr&#225;ficos apenas liga os dois pontos.</p>",
     "The <em>Trend</em> tab shows every year at once. The 2018, 2019 and 2020 Censuses are not in MAPA-GR: between 2017 and 2021 the chart lines merely join the two points.</p>"),
    ("A busca vale s&#243; para a aba <em>Top IES</em>.", "The search applies only to the <em>Top IES</em> tab."),
    ('title="Polos de EAD fora do Brasil (cerca de 2,5 mil matr&#237;culas)"', 'title="Distance-learning centres outside Brazil (about 2.5 thousand enrolments)"'),
    ('value="EX" checked> Exterior (polos EAD)</label>', 'value="EX" checked> Abroad (distance-learning centres)</label>'),
    ("Vagas e inscritos do EAD (e do semipresencial) s\\u00e3o informados por curso, n\\u00e3o por polo: entram na UF da sede da institui\\u00e7\\u00e3o. Matr\\u00edculas, ingressantes e concluintes ficam na UF do polo.",
     "Places and applicants for distance (and blended) learning are reported per programme, not per centre: they count in the state of the institution’s main campus. Enrolments, entrants and graduates stay in the state of the centre."),
    ("Os tipos se sobrep\\u00f5em (um estudante pode ter escola p\\u00fablica, renda e cor/ra\\u00e7a ao mesmo tempo): as barras n\\u00e3o somam o total de ",
     "The types overlap (one student may hold state-school, income and race quotas at once): the bars do not add up to the total of "),
    (" matr\\u00edculas com reserva de vaga.</p>", " enrolments under quotas.</p>"),
    ("% das matr\\u00edculas com reserva)'", "% of the enrolments under quotas)'"),
    ("Os filtros de UF e regi\\u00e3o usam aqui a sede da institui\\u00e7\\u00e3o; a matr\\u00edcula \\u00e9 a de todos os seus polos.",
     "The state and region filters use the main campus here; enrolments cover all of the institution’s centres."),
    ("Filtros aplicados: \\u00e1reas, modalidade, grau, regi\\u00e3o, UF e categoria administrativa. Eixo Y reflete a m\\u00e9trica selecionada.",
     "Filters applied: field, mode, degree, region, state and administrative category. The Y axis shows the selected metric."),
    ('title="Ingressantes por todas as formas de entrada, divididos pelas vagas ofertadas no ano">Ingr. / vagas</th>', 'title="Entrants by every admission route, divided by the places offered in the year">Entrants / places</th>'),
    ("Matr. ' + ANO_INI", "Enrol. ' + ANO_INI"),
    ("labels:['Feminino','Masculino']", "labels:['Female','Male']"),
    ("labels:['Branca','Preta','Parda','Amarela','Ind\\u00edgena','N\\u00e3o declarada']", "labels:['White','Black','Mixed','Asian','Indigenous','Not declared']"),
    ("labels:['Diurno','Noturno']", "labels:['Daytime','Evening']"),
    ("'Pessoa com defici\\u00eancia','Outras']", "'Disability quota','Other']"),
    ("'Especial (p\\u00fablica, art. 242)'", "'Special (public, art. 242)'"),
    ("{'1':'Bacharelado','2':'Licenciatura','3':'Tecnol\\u00f3gico',", "{'1':'Bachelor','2':'Teaching degree','3':'Technologist',"),
    ("'    Não declarada: '", "'    Not declared: '"),
    ("text:'Matr\\u00edculas'", "text:'Enrolments'"),
    ("<h3>M&#233;trica principal</h3>", "<h3>Main metric</h3>"),
    ('<option value="mat" selected>Matr&#237;culas ativas</option>',
     '<option value="mat" selected>Active enrolments</option>'),
    ('<option value="ing">Ingressantes</option>', '<option value="ing">New entrants</option>'),
    ('<option value="con">Concluintes</option>', '<option value="con">Graduates</option>'),
    ('<option value="vg">Vagas ofertadas</option>', '<option value="vg">Places offered</option>'),
    ('<option value="insc">Inscritos no processo seletivo</option>',
     '<option value="insc">Applicants</option>'),
    ('<option value="mat_pcd">Matr&#237;culas &#8212; PCD</option>',
     '<option value="mat_pcd">Enrolments &#8212; students with disabilities</option>'),
    ('<option value="mat_fies">Matr&#237;culas &#8212; FIES</option>',
     '<option value="mat_fies">Enrolments &#8212; FIES student loan</option>'),
    ('<option value="mat_prouni_i">Matr&#237;culas &#8212; PROUNI Integral</option>',
     '<option value="mat_prouni_i">Enrolments &#8212; PROUNI full scholarship</option>'),
    ('<option value="mat_prouni_p">Matr&#237;culas &#8212; PROUNI Parcial</option>',
     '<option value="mat_prouni_p">Enrolments &#8212; PROUNI partial scholarship</option>'),
    ('<option value="mat_rv">Matr&#237;culas &#8212; Reserva de vagas (cotas)</option>',
     '<option value="mat_rv">Enrolments &#8212; affirmative-action quotas</option>'),
    ('<option value="sit_tra">Situa&#231;&#227;o &#8212; Trancada</option>',
     '<option value="sit_tra">Status &#8212; suspended</option>'),
    ('<option value="sit_des">Situa&#231;&#227;o &#8212; Desvinculada</option>',
     '<option value="sit_des">Status &#8212; dropped out</option>'),
    ("<h3>Grande &#193;rea</h3>", "<h3>Broad field</h3>"),
    ("<h3>Modalidade</h3>", "<h3>Delivery mode</h3>"),
    ('class="mod-chk" value="1" checked> Presencial</label>',
     'class="mod-chk" value="1" checked> On campus</label>'),
    ('class="mod-chk" value="2" checked> EAD</label>',
     'class="mod-chk" value="2" checked> Distance learning</label>'),
    ('class="mod-chk" value="3" checked> Semipresencial (2025+)</label>',
     'class="mod-chk" value="3" checked> Blended (2025+)</label>'),
    # rotulos de modalidade nos graficos (v2.11.0)
    ("const MOD_LABEL  = {'1':'Presencial','2':'EAD','3':'Semipresencial'};",
     "const MOD_LABEL  = {'1':'On campus','2':'Distance learning','3':'Blended'};"),
    ("{ label:'Presencial', data: pres,", "{ label:'On campus', data: pres,"),
    ("{ label:'EAD',        data: ead,", "{ label:'Distance learning', data: ead,"),
    ("{ label:'Semipresencial', data: semi,", "{ label:'Blended', data: semi,"),
    ("<h3>Grau Acad&#234;mico</h3>", "<h3>Degree type</h3>"),
    ('class="grau-chk" value="1" checked> Bacharelado</label>',
     'class="grau-chk" value="1" checked> Bachelor</label>'),
    ('class="grau-chk" value="2" checked> Licenciatura</label>',
     'class="grau-chk" value="2" checked> Teaching degree</label>'),
    ('class="grau-chk" value="3" checked> Tecnol&#243;gico</label>',
     'class="grau-chk" value="3" checked> Technologist</label>'),
    ('class="grau-chk" value="4" checked> &#193;rea b&#225;sica (ABI) e sequenciais</label>',
     'class="grau-chk" value="4" checked> Basic-cycle (ABI) and short sequential</label>'),
    ("<h3>Regi&#227;o</h3>", "<h3>Region</h3>"),
    ('class="reg-chk" value="N" checked> Norte</label>',
     'class="reg-chk" value="N" checked> North</label>'),
    ('class="reg-chk" value="NE" checked> Nordeste</label>',
     'class="reg-chk" value="NE" checked> Northeast</label>'),
    ('class="reg-chk" value="CO" checked> Centro-Oeste</label>',
     'class="reg-chk" value="CO" checked> Central-West</label>'),
    ('class="reg-chk" value="SE" checked> Sudeste</label>',
     'class="reg-chk" value="SE" checked> Southeast</label>'),
    ('class="reg-chk" value="S" checked> Sul</label>',
     'class="reg-chk" value="S" checked> South</label>'),
    ('cursor:pointer;">Todos</button>', 'cursor:pointer;">All</button>', 2),
    ('cursor:pointer;">Nenhum</button>', 'cursor:pointer;">None</button>', 2),
    ("<h3>Categoria Administrativa</h3>", "<h3>Administrative category</h3>"),
    ('class="cat-chk" value="1" checked> P&#250;blica Federal</label>',
     'class="cat-chk" value="1" checked> Federal public</label>'),
    ('class="cat-chk" value="2" checked> P&#250;blica Estadual</label>',
     'class="cat-chk" value="2" checked> State public</label>'),
    ('class="cat-chk" value="3" checked> P&#250;blica Municipal</label>',
     'class="cat-chk" value="3" checked> Municipal public</label>'),
    ('class="cat-chk" value="4" checked> Privada c/ fins</label>',
     'class="cat-chk" value="4" checked> Private for-profit</label>'),
    ('class="cat-chk" value="5" checked> Privada s/ fins</label>',
     'class="cat-chk" value="5" checked> Private non-profit</label>'),
    ('class="cat-chk" value="7" checked> Especial (p&#250;blica, art. 242 da CF)</label>',
     'class="cat-chk" value="7" checked> Special (public, art. 242)</label>'),
    ("<h3>&#128269; Buscar por sigla da IES</h3>", "<h3>&#128269; Search by institution acronym</h3>"),
    ('<label><input type="checkbox" id="searchEnabled"> Filtrar por sigla</label>',
     '<label><input type="checkbox" id="searchEnabled"> Filter by acronym</label>'),
    ('placeholder="ex: USP, UFRJ, UNB"', 'placeholder="e.g.: USP, UFRJ, UNB"'),
    ('onclick="atualizar()">Atualizar Estat&#237;sticas</button>',
     'onclick="atualizar()">Update statistics</button>'),
    ('onclick="marcarTodos()">Marcar todos</button>', 'onclick="marcarTodos()">Select all</button>'),
    ('onclick="desmarcarTodos()">Desmarcar todos</button>',
     'onclick="desmarcarTodos()">Clear all</button>'),
    ("<h3>&#128230; Exportar</h3>", "<h3>&#128230; Export</h3>"),
    ('onclick="exportCSV()">Exportar CSV</button>', 'onclick="exportCSV()">Export CSV</button>'),
    ('onclick="exportReport()">Relat&#243;rio TXT</button>',
     'onclick="exportReport()">TXT report</button>'),
    ('onclick="exportPNGs()" style="background:#FF9800;">Gr&#225;ficos PNG</button>',
     'onclick="exportPNGs()" style="background:#FF9800;">Charts as PNG</button>'),
    ('margin-top:16px;">&#128200; Painel Principal</button>',
     'margin-top:16px;">&#128200; Main panel</button>'),
    ('margin-top:4px;">? Ajuda / Documenta&#231;&#227;o</button>',
     'margin-top:4px;">? Help / Documentation</button>'),
    ('title="Pedir um ajuste, apontar um dado errado ou sugerir uma melhoria">&#128161; '
     'Sugerir melhoria</button>',
     'title="Ask for a change, report wrong data or suggest an improvement">&#128161; '
     'Suggest an improvement</button>'),
    ('<p id="loadingMsg">Carregando dados do Censo da Educa&#231;&#227;o Superior...</p>',
     '<p id="loadingMsg">Loading Higher Education Census data...</p>'),

    # -------------------------------------------------------- JS: metricas
    (r"'Matr\u00edculas ativas'", "'Active enrolments'"),
    ("'Vagas ofertadas'", "'Places offered'"),
    (r"'Matr\u00edculas \u2014 PCD'", "'Enrolments — with disabilities'"),
    (r"'Matr\u00edculas \u2014 FIES'", "'Enrolments — FIES'"),
    (r"'Matr\u00edculas \u2014 PROUNI Integral'", "'Enrolments — PROUNI full'"),
    (r"'Matr\u00edculas \u2014 PROUNI Parcial'", "'Enrolments — PROUNI partial'"),
    (r"'Matr\u00edculas \u2014 Reserva de vagas'", "'Enrolments — quotas'"),
    (r"'Situa\u00e7\u00e3o \u2014 Trancada'", "'Status — suspended'"),
    (r"'Situa\u00e7\u00e3o \u2014 Desvinculada'", "'Status — dropped out'"),
    (r"'Matr\u00edculas \u2014 60+ anos'", "'Enrolments — aged 60+'"),
    (r"'\u00c1rea b\u00e1sica / sequencial'", "'Basic-cycle / sequential'"),
    (r"'P\u00fablica Federal'", "'Federal public'"),
    (r"'P\u00fablica Estadual'", "'State public'"),
    (r"'P\u00fablica Municipal'", "'Municipal public'"),
    ("'Privada c/ fins lucrativos'", "'Private for-profit'"),
    ("'Privada s/ fins lucrativos'", "'Private non-profit'"),

    # -------------------------------------------------------- JS: telas e abas
    ('<div class="card"><h2>Nenhum dado encontrado</h2><p>Ajuste os filtros na barra lateral.</p></div>',
     '<div class="card"><h2>No data found</h2><p>Adjust the filters in the sidebar.</p></div>'),
    ("'Filtro vazio'", "'No results'"),
    (r'<div class="card"><h2>Vis\u00e3o Geral &#8212; Censo ',
     '<div class="card"><h2>Overview &#8212; Census '),
    (r'</div><div class="label">Matr\u00edculas</div></div>',
     '</div><div class="label">Enrolments</div></div>'),
    ('</div><div class="label">Ingressantes</div></div>',
     '</div><div class="label">New entrants</div></div>'),
    ('</div><div class="label">Concluintes</div></div>',
     '</div><div class="label">Graduates</div></div>'),
    ('</div><div class="label">Vagas</div></div>', '</div><div class="label">Places</div></div>'),
    ('</div><div class="label">Inscritos</div></div>',
     '</div><div class="label">Applicants</div></div>'),
    ("' (filtro)</div></div>'", "' (filtered)</div></div>'"),
    (r"'. Ano de refer\u00eancia: <strong>'", "'. Reference year: <strong>'"),
    (r'''onclick="switchSection(this)">&#128200; Evolu\u00e7\u00e3o ' + ANO_INI + '-' + ANO_FIM + '</div>''',
     '''onclick="switchSection(this)">&#128200; Trend ' + ANO_INI + '-' + ANO_FIM + '</div>'''),
    (r'onclick="switchSection(this)">Por \u00c1rea</div>', 'onclick="switchSection(this)">By field</div>'),
    (r'onclick="switchSection(this)">Por Regi\u00e3o / UF</div>',
     'onclick="switchSection(this)">By region / state</div>'),
    ('onclick="switchSection(this)">Grau / Modalidade</div>',
     'onclick="switchSection(this)">Degree / mode</div>'),
    ('onclick="switchSection(this)">Demografia</div>',
     'onclick="switchSection(this)">Demographics</div>'),
    (r'onclick="switchSection(this)">Inclus\u00e3o / Financiamento</div>',
     'onclick="switchSection(this)">Inclusion / funding</div>'),
    ('onclick="switchSection(this)">Cat. Administrativa</div>',
     'onclick="switchSection(this)">Admin. category</div>'),

    # -------------------------------------------------------- JS: cartoes
    (r'<div class="card"><h2>Evolu\u00e7\u00e3o nacional &#8212; ',
     '<div class="card"><h2>National trend &#8212; '),
    (r"<h2>Crescimento total ' + ANO_INI + '\u2192' + ANO_FIM + ' (principais m\u00e9tricas, sem filtros)</h2>",
     '''<h2>Total growth ' + ANO_INI + '→' + ANO_FIM + ' (main metrics, unfiltered)</h2>'''),
    (r"<h2>CAGR ' + ANO_INI + '\u2192' + ANO_FIM + ' (principais m\u00e9tricas, sem filtros)</h2>", '''<h2>CAGR ' + ANO_INI + '→' + ANO_FIM + ' (main metrics, unfiltered)</h2>'''),
    ('<div class="card"><h2>Totais nacionais por ano (sem filtros)</h2>',
     '<div class="card"><h2>National totals by year (unfiltered)</h2>'),
    (r"""setChartType(\'pie\', this)">Pizza</button>""", r"""setChartType(\'pie\', this)">Pie</button>"""),
    (r"""setChartType(\'bar\', this)">Barras</button>""", r"""setChartType(\'bar\', this)">Bars</button>"""),
    (r"""setChartType(\'doughnut\', this)">Rosca</button>""",
     r"""setChartType(\'doughnut\', this)">Doughnut</button>"""),
    (r"' por Grande \u00c1rea</h2>'", "' by broad field</h2>'"),
    (r"<h2>Crescimento ' + ANO_INI + '\u2192' + ANO_FIM + ' por Grande \u00c1rea (matr\u00edculas)</h2>",
     '''<h2>Growth ' + ANO_INI + '→' + ANO_FIM + ' by broad field (enrolments)</h2>'''),
    (r'<div class="card"><h2>Detalhamento por Grande \u00c1rea &#8212; ',
     '<div class="card"><h2>Breakdown by broad field &#8212; '),
    (r"' por Regi\u00e3o</h2>'", "' by region</h2>'"),
    ("' por UF</h2>'", "' by state</h2>'"),
    (r'<div class="card"><h2>Detalhamento por Regi\u00e3o &#8212; ',
     '<div class="card"><h2>Breakdown by region &#8212; '),
    ('<div class="card"><h2>Detalhamento por UF &#8212; ',
     '<div class="card"><h2>Breakdown by state &#8212; '),
    ("' por Modalidade</h2>'", "' by delivery mode</h2>'"),
    ("' por Grau</h2>'", "' by degree type</h2>'"),
    (r'<div class="card"><h2>Evolu\u00e7\u00e3o por modalidade (matr\u00edculas)</h2>',
     '<div class="card"><h2>Trend by delivery mode (enrolments)</h2>'),
    (r'<div class="card"><h2>Grau \u00d7 Modalidade &#8212; ',
     '<div class="card"><h2>Degree × mode &#8212; '),
    (r"<h2>G\u00eanero (matr\u00edculas ativas)</h2>", '<h2>Gender (active enrolments)</h2>'),
    (r"<h2>Cor / Ra\u00e7a (matr\u00edculas ativas)</h2>", '<h2>Colour / race (active enrolments)</h2>'),
    (r'<div class="card"><h2>Faixa et\u00e1ria das matr\u00edculas ativas</h2>',
     '<div class="card"><h2>Age range of active enrolments</h2>'),
    (r'<div class="card"><h2>Matr\u00edculas por turno (presencial)</h2>',
     '<div class="card"><h2>Enrolments by time of day (on campus)</h2>'),
    (r"<h2>Evolu\u00e7\u00e3o FIES &#8212; matr\u00edculas ' + ANO_INI + '\u2192' + ANO_FIM + '</h2>",
     '''<h2>FIES trend &#8212; enrolments ' + ANO_INI + '→' + ANO_FIM + '</h2>'''),
    (r"<h2>Evolu\u00e7\u00e3o PROUNI &#8212; matr\u00edculas ' + ANO_INI + '\u2192' + ANO_FIM + '</h2>",
     '''<h2>PROUNI trend &#8212; enrolments ' + ANO_INI + '→' + ANO_FIM + '</h2>'''),
    ('<h2>Reserva de vagas (cotas) por tipo &#8212; ',
     '<h2>Affirmative-action quotas by type &#8212; '),
    (r"<h2>Matr\u00edculas PCD ' + ANO_INI + '\u2192' + ANO_FIM + '</h2>", '''<h2>Enrolments of students with disabilities ' + ANO_INI + '→' + ANO_FIM + '</h2>'''),
    (r'<div class="card"><h2>Top 30 IES por matr\u00edculas &#8212; ',
     '<div class="card"><h2>Top 30 institutions by enrolments &#8212; '),
    ('<div class="card"><h2>Detalhamento Top 50 IES</h2>',
     '<div class="card"><h2>Breakdown of the top 50 institutions</h2>'),
    (r"<h2>Matr\u00edculas por Categoria Administrativa</h2>",
     '<h2>Enrolments by administrative category</h2>'),
    (r"<h2>Evolu\u00e7\u00e3o P\u00fablica vs Privada ' + ANO_INI + '\u2192' + ANO_FIM + '</h2>",
     '''<h2>Public vs. private ' + ANO_INI + '→' + ANO_FIM + '</h2>'''),
    ('<div class="card"><h2>Detalhamento por Categoria &#8212; ',
     '<div class="card"><h2>Breakdown by category &#8212; '),

    # -------------------------------------------------------- JS: rotulos
    (r"' matr\u00edculas | '", "' enrolments | '"),
    ("' ingress. | '", "' entrants | '"),
    ("' concl.'", "' graduates'"),
    (r"'Varia\u00e7\u00e3o total (%)'", "'Total change (%)'"),
    ("'CAGR (% a.a.)'", "'CAGR (% p.a.)'"),
    ("'PROUNI Integral'", "'PROUNI full'"),
    ("'PROUNI Parcial'", "'PROUNI partial'"),
    (r"'\u00c9tnico-racial'", "'Ethnic/racial quota'"),
    (r"'Escola P\u00fablica'", "'State-school quota'"),
    ("'Social / Renda'", "'Social / income quota'"),
    (r"'Matr\u00edculas PCD'", "'Enrolments with disabilities'"),
    ("'Ingressantes: '", "'New entrants: '"),
    ("'Concluintes: '", "'Graduates: '"),
    ("'Nada a exportar'", "'Nothing to export'", 2),
    ("' linhas exportadas'", "' rows exported'"),
    ("'Relatório TXT salvo'", "'TXT report saved'"),
    ("'Nenhum gráfico para exportar'", "'No chart to export'"),
    ("' gráficos exportados'", "' charts exported'"),
    # v2.11.7: menu de escolha dos gráficos PNG
    ("'Gráficos PNG: escolha quais gerar'", "'PNG charts: choose which to generate'"),
    ("'Cada gráfico já segue os filtros aplicados. Desmarque os que não quer baixar.'",
     "'Each chart already follows the filters applied. Untick the ones you do not want to download.'"),
    ("'Marcar todos'", "'Select all'"),
    ("'Desmarcar todos'", "'Clear all'"),
    ("'Cancelar'", "'Cancel'"),
    ("'Gerar'", "'Generate'"),
    ("'Todos os {n} gráficos serão gerados'", "'All {n} charts will be generated'"),
    ("'{k} de {n} gráficos serão gerados'", "'{k} of {n} charts will be generated'"),
    ("'1 de {n} gráficos será gerado'", "'1 of {n} charts will be generated'"),
    ("'Nenhum gráfico marcado'", "'No chart selected'"),

    # -------------------------------------------------------- JS: relatorio TXT
    ("'  MAPA-GR — CENSO DA EDUCAÇÃO SUPERIOR'", "'  MAPA-GR — HIGHER EDUCATION CENSUS'"),
    ("'  Gerado em: '", "'  Generated on: '"),
    ("'  Fonte: INEP — Microdados (download.inep.gov.br)'",
     "'  Source: INEP — microdata (download.inep.gov.br)'"),
    ("'FILTROS APLICADOS:'", "'FILTERS APPLIED:'"),
    ("'  Ano: '", "'  Year: '"),
    ("'  Métrica principal: '", "'  Main metric: '"),
    ("'  Grandes áreas: '", "'  Broad fields: '"),
    ("'  Modalidades: '", "'  Delivery modes: '"),
    ("'  Graus: '", "'  Degree types: '"),
    ("'  Regiões: '", "'  Regions: '"),
    ("' selecionada(s)'", "' selected'"),
    ("'  Categorias administrativas: '", "'  Administrative categories: '"),
    ("'  Busca IES: \"'", "'  Institution search: \"'"),
    ("'TOTAIS (FILTRO):'", "'TOTALS (FILTERED):'"),
    ("'  Matrículas: '", "'  Enrolments: '"),
    ("'  Ingressantes: '", "'  New entrants: '"),
    ("'  Concluintes: '", "'  Graduates: '"),
    ("'  Vagas ofertadas: '", "'  Places offered: '"),
    ("'  Inscritos: '", "'  Applicants: '"),
    ("'TOTAIS NACIONAIS POR ANO (sem filtros):'", "'NATIONAL TOTALS BY YEAR (unfiltered):'"),
    ("'CRESCIMENTO ' + ANO_INI + ' → ' + ANO_FIM + ' (totais nacionais):'", "'GROWTH ' + ANO_INI + ' → ' + ANO_FIM + ' (national totals):'"),
    ("' a.a.'", "' p.a.'", 2),
    ("'POR GRANDE ÁREA ('", "'BY BROAD FIELD ('"),
    ("'POR REGIÃO ('", "'BY REGION ('"),
    ("'TOP 10 UFs POR MATRÍCULAS ('", "'TOP 10 STATES BY ENROLMENTS ('"),
    ("'DEMOGRAFIA ('", "'DEMOGRAPHICS ('"),
    ("'  Gênero — F: '", "'  Gender — F: '"),
    ("'  Cor/Raça:'", "'  Colour/race:'"),
    ("'    Branca:    '", "'    White:     '"),
    ("'    Preta:     '", "'    Black:     '"),
    ("'    Parda:     '", "'    Mixed:     '"),
    ("'    Amarela:   '", "'    Asian:     '"),
    ("'    Indígena:  '", "'    Indigenous:'"),
    ("'  Reserva de vagas (cotas): '", "'  Affirmative-action quotas: '"),
    ("'Fonte: INEP — Portal de Dados Abertos'", "'Source: INEP — Open Data Portal'"),
    ("toLocaleString('pt-BR', { minimumFractionDigits: d", "toLocaleString('en-US', { minimumFractionDigits: d"),
    # ---- v2.16.1: grandes áreas, cabeçalhos de tabela e linhas do relatório
    ("exatas:'Ci\\u00eancias Exatas e da Terra', engenharias:'Engenharias', saude:'Ci\\u00eancias da Sa\\u00fade',", "exatas:'Exact and Earth Sciences', engenharias:'Engineering', saude:'Health Sciences',"),
    ("agrarias:'Ci\\u00eancias Agr\\u00e1rias', sociais:'Ci\\u00eancias Sociais Aplicadas',", "agrarias:'Agricultural Sciences', sociais:'Applied Social Sciences',"),
    ("humanas:'Ci\\u00eancias Humanas / Educa\\u00e7\\u00e3o', letras:'Lingu\\u00edstica, Letras e Artes',", "humanas:'Humanities / Education', letras:'Linguistics, Literature and Arts',"),
    ("servicos:'Servi\\u00e7os / Programas B\\u00e1sicos'", "servicos:'Services / Basic Programmes'"),
    ('<th>Ano</th>', '<th>Year</th>'),
    ('<th class="num">Matr\\u00edculas</th>', '<th class="num">Enrolments</th>', 7),
    ('<th class="num">Ingress.</th>', '<th class="num">Entrants</th>', 7),
    ('<th class="num">Concluintes</th>', '<th class="num">Graduates</th>'),
    ('<th class="num">Concl.</th>', '<th class="num">Graduates</th>', 6),
    ('<th class="num">Vagas</th>', '<th class="num">Places</th>', 2),
    ('<th class="num">Inscritos</th>', '<th class="num">Applicants</th>'),
    ('<th>\\u00c1rea</th>', '<th>Field</th>'),
    ('<th>UF</th>', '<th>State</th>'),
    ('<th>Regi\\u00e3o</th>', '<th>Region</th>', 2),
    ('<th>Grau</th>', '<th>Degree</th>'),
    ('<th>Modalidade</th>', '<th>Mode</th>'),
    ('<th>IES</th><th>UF (sede)</th><th>Cat.Adm</th>', '<th>Institution</th><th>State (main campus)</th><th>Admin. cat.</th>'),
    ('<th>Categoria</th>', '<th>Category</th>'),
    ('Fonte: INEP — Microdados do Censo da Educa\\u00e7\\u00e3o Superior, gerado em ', 'Source: INEP — Higher Education Census microdata, generated on '),
    ('Gr\\u00e1fico:</span>', 'Chart:</span>'),
    ("label:'P\\u00fablica'", "label:'Public'"),
    ("label:'Privada'", "label:'Private'"),
    ("label:'Matr\\u00edculas', data: totNacMat", "label:'Enrolments', data: totNacMat"),
    ("label:'Ingressantes', data: totNacIng", "label:'New entrants', data: totNacIng"),
    ("label:'Concluintes',  data: totNacCon", "label:'Graduates',  data: totNacCon"),
    ("' matr\\u00edculas',", "' enrolments',"),
    ("'# Fonte: INEP — Microdados do Censo da Educação Superior\\n'", "'# Source: INEP — Higher Education Census microdata\\n'"),
    ("'# Ano de referência: '", "'# Reference year: '"),
    ("padR('Ano',6) + padL('Matrículas',14) + padL('Ingres.',14) + padL('Concluintes',14)", "padR('Year',6) + padL('Enrolments',14) + padL('Entrants',14) + padL('Graduates',14)"),
    ("padR('Área',32) + padL('Matrículas',14) + padL('%',8) + padL('Ingres.',14)", "padR('Field',32) + padL('Enrolments',14) + padL('%',8) + padL('Entrants',14)"),
    ("'  Ingres.: '", "'  Entrants: '"),
    ("ing:'Ingressantes', con:'Concluintes',", "ing:'New entrants', con:'Graduates',"),
    ("insc:'Inscritos',", "insc:'Applicants',"),
]


# ==========================================================================
# help-doc.html — so o cabecalho e a navegacao entram aqui.
# O CORPO do documento nao e traduzido por esta tabela: e texto longo, tratado
# secao a secao pelos arquivos de i18n/doc_en/ (ver secoes_de_documento no
# gerador). Fatiar prosa em centenas de pares seria ilegivel e quebradico.
# ==========================================================================
HELP_DOC = [
    ("<title>MAPA-GR v2.16.1 — Documentação e Fontes de Dados</title>",
     "<title>MAPA-GR v2.16.1 — Documentation and Data Sources</title>"),
    ('content="Documentação do MAPA-GR: metodologia, glossário dos indicadores do SINAES '
     '(CPC, ENADE, IDD, IGC) e fontes de dados públicas do INEP.">',
     'content="MAPA-GR documentation: methodology, a glossary of the SINAES indicators '
     '(CPC, ENADE, IDD, IGC) and INEP public data sources.">', 3),
    ('<meta property="og:title" content="MAPA-GR — Documentação e Fontes de Dados">',
     '<meta property="og:title" content="MAPA-GR — Documentation and Data Sources">'),
    ("<h1><em>MAPA-GR</em> — Documentação v2.16.1</h1>",
     "<h1><em>MAPA-GR</em> — Documentation v2.16.1</h1>"),
    ("<div>v2.16.1 — Dezembro 2026</div>", "<div>v2.16.1 — December 2026</div>"),
    ("            ← Voltar\n", "            ← Back\n"),
    ('id="nav-sobre">Sobre</a>', 'id="nav-sobre">About</a>'),
    ('id="nav-areas">Grandes Áreas</a>', 'id="nav-areas">Broad fields</a>'),
    ('id="nav-uso">Como Usar</a>', 'id="nav-uso">How to use</a>'),
    ('id="nav-indicadores">Indicadores SINAES</a>', 'id="nav-indicadores">SINAES indicators</a>'),
    ('id="nav-cpc-censo">CPC × Censo</a>', 'id="nav-cpc-censo">CPC × Census</a>'),
    ('id="nav-fontes">Fontes de Dados</a>', 'id="nav-fontes">Data sources</a>'),
    ('id="nav-stats">Estatísticas</a>', 'id="nav-stats">Statistics</a>'),
    ('id="nav-versoes">Versões</a>', 'id="nav-versoes">Versions</a>'),

    # historico: as linhas mais recentes vao em ingles (antes eram coladas a mao em en/)
    ('        <tr><td><strong>v2.11.4</strong></td><td>2026-12-03</td><td><strong>Censo no celular.</strong> O menu de filtros passa a fechar sozinho ao tocar em “Atualizar Estatísticas” (antes cobria o botão ☰ e os resultados). O botão “Gráficos PNG” agora salva os gráficos de <strong>todas</strong> as abas (antes, os das abas fechadas falhavam e só os da aba aberta eram salvos); cada arquivo leva o nome do gráfico.</td></tr>',
     '        <tr><td><strong>v2.11.4</strong></td><td>2026-12-03</td><td><strong>Census on mobile.</strong> The filter menu now closes by itself on “Update statistics” (it used to cover the ☰ button and the results). The “Charts as PNG” button now saves the charts of <strong>all</strong> tabs (charts in closed tabs used to fail, so only the open tab was saved); each file carries the chart name.</td></tr>'),
    ('        <tr><td><strong>v2.11.5</strong></td><td>2026-12-04</td><td><strong>Rótulos das UFs.</strong> Os gráficos de barras por UF (Painel, Estatísticas e Censo) passam a mostrar a sigla de <strong>todos</strong> os estados; antes o Chart.js pulava rótulos quando o espaço era curto (no Nordeste, só PE, BA, RN, PI e AL apareciam). Com muitas UFs, as siglas giram em vez de sumir.</td></tr>',
     '        <tr><td><strong>v2.11.5</strong></td><td>2026-12-04</td><td><strong>State labels.</strong> The bar charts by state (Dashboard, Statistics and Census) now show the abbreviation of <strong>every</strong> state; Chart.js used to skip labels when space was short (in the Northeast only PE, BA, RN, PI and AL appeared). With many states, the labels rotate instead of disappearing.</td></tr>'),
    ('        <tr><td><strong>v2.11.6</strong></td><td>2026-12-04</td><td><strong>Siglas maiores.</strong> As siglas das UFs nos gráficos de barras por UF voltam ao tamanho padrão (12 px); só giram quando falta espaço.</td></tr>',
     '        <tr><td><strong>v2.11.6</strong></td><td>2026-12-04</td><td><strong>Larger labels.</strong> The state abbreviations in the bar charts by state return to the default size (12 px); they rotate only when space is short.</td></tr>'),
    ('        <tr><td><strong>v2.11.7</strong></td><td>2026-12-07</td><td><strong>Escolha dos gráficos PNG no Censo.</strong> O botão Gráficos PNG abre um menu com o nome de cada gráfico, agrupado pela aba e todos marcados; desmarque os que não quer (ou use Marcar todos / Desmarcar todos) e o contador mostra quantos serão gerados. O número no nome do arquivo é o mesmo do menu.</td></tr>',
     '        <tr><td><strong>v2.11.7</strong></td><td>2026-12-07</td><td><strong>Choosing the PNG charts in the Census.</strong> The PNG charts button opens a menu with the name of every chart, grouped by tab and all ticked; untick the ones you do not want (or use Select all / Clear all) and the counter shows how many will be generated. The number in the file name matches the menu.</td></tr>'),
    ('        <tr><td><strong>v2.11.8</strong></td><td>2026-12-10</td><td><strong>Arredondamento único dos indicadores.</strong> Os dados guardavam CPC, Enade, IDD e insumos já arredondados em 3 casas, e as telas arredondavam de novo para 2; um valor como 2,1747 (Enade de 2017) virava 2,175 e aparecia como 2,18. Agora os arquivos guardam o valor exato publicado pelo INEP e cada número é arredondado uma única vez, meio para cima, na hora de exibir (o arredondamento binário do navegador também mostrava 2,175, com 3 casas no CPC 2021, como 2,17). Ranking, tabelas, gráficos e relatório TXT do painel e do comparador. Rankings com empate em 3 casas passam a ser desempatados pelo valor exato.</td></tr>',
     "        <tr><td><strong>v2.11.8</strong></td><td>2026-12-10</td><td><strong>Single rounding of the indicators.</strong> The data stored CPC, Enade, IDD and input scores already rounded to 3 decimals, and the screens rounded them again to 2; a value such as 2.1747 (Enade 2017) became 2.175 and was shown as 2.18. The files now keep the exact value published by INEP and each number is rounded only once, half up, when displayed (the browser's binary rounding also showed 2.175, with 3 decimals in CPC 2021, as 2.17). Ranking, tables, charts and TXT report of the dashboard and the comparator. Rankings tied at 3 decimals are now broken by the exact value.</td></tr>"),
    ('        <tr><td><strong>v2.12.0</strong></td><td>2026-12-11</td><td><strong>Evasão por curso.</strong> Nova página <a href="evasao.html" style="color:var(--accent);font-weight:700;">Evasão por curso (INEP)</a>, aberta pelo botão 🚪 do painel: taxas de desistência, conclusão e permanência das turmas de 2016 e 2017 acompanhadas pelo INEP até 2025 (Indicadores de Trajetória da Educação Superior), em 26.619 cursos. Três momentos (fim do 1º ano, fim do prazo do curso e 2025), filtros por área, grau, modalidade, região, UF, rede e sigla, e quatro abas: visão geral, por recorte (área, UF, rede, instituição…), evasão × CPC e lista de cursos ordenável. Exporta CSV, relatório TXT e PNG. As taxas somadas são recalculadas das contagens, como faz o INEP.</td></tr>',
     '        <tr><td><strong>v2.12.0</strong></td><td>2026-12-11</td><td><strong>Dropout by programme.</strong> New page <a href="evasao.html" style="color:var(--accent);font-weight:700;">Dropout by programme (INEP)</a>, opened by the 🚪 button of the dashboard: dropout, completion and retention rates of the 2016 and 2017 entering classes followed by INEP up to 2025 (Higher Education Trajectory Indicators), in 26,619 programmes. Three points of measurement (end of the 1st year, end of the standard duration and 2025), filters by field, degree type, delivery mode, region, state, sector and acronym, and four tabs: overview, by breakdown (field, state, sector, institution…), dropout × CPC and a sortable list of programmes. Exports CSV, TXT report and PNG. Aggregated rates are recomputed from the counts, as INEP does.</td></tr>'),
    ('        <tr><td><strong>v2.12.1</strong></td><td>2026-12-11</td><td><strong>Aviso e metodologia da evasão.</strong> Logo após o “Concordo”, um aviso em vermelho, piscando por 5 s, anuncia o módulo de Evasão; fecha pelo OK ou sozinho. Quem já tinha concordado com os termos volta a vê-los uma vez. O botão 🚪 <b>Evasão por curso (INEP)</b> da barra lateral passa a abrir antes uma janela com a metodologia do INEP (de onde vêm os dados, a conta da desistência acumulada, os três momentos da medida e o cuidado com a troca de curso) e as opções básicas de análise; o OK no fim dela abre o painel de Evasão com o menu de filtros aberto e em destaque.</td></tr>',
     '        <tr><td><strong>v2.12.1</strong></td><td>2026-12-11</td><td><strong>Dropout notice and methodology.</strong> Right after “I agree”, a red notice blinking for 5 s announces the Dropout module; it closes with OK or on its own. Users who had already accepted the terms see them once more. The sidebar 🚪 <b>Dropout by programme (INEP)</b> button now first opens a window with INEP’s methodology (where the data come from, the cumulative dropout rate, the three measurement points and the caveat about changing programme) and the basic analysis options; the OK at its end opens the Dropout panel with the filter menu open and highlighted.</td></tr>'),
    ('        <tr><td><strong>v2.12.2</strong></td><td>2026-12-11</td><td><strong>Evasão no prazo sem viés.</strong> Na turma de 2017, os 21 cursos com prazo de integralização de 10 anos só chegam ao fim do prazo em 2026, depois dos dados, e entravam na taxa “no fim do prazo” com zero desistentes e todos os ingressantes no denominador, o que puxava a taxa para baixo. Agora esses cursos ficam de fora da conta no prazo (aparecem com “—”), e os ingressantes deles saem do denominador. Efeito nacional: 54,65 % → 54,68 % na turma de 2017; a turma de 2016 não muda.</td></tr>',
     '        <tr><td><strong>v2.12.2</strong></td><td>2026-12-11</td><td><strong>Unbiased dropout at the end of standard duration.</strong> In the 2017 class, the 21 programmes with a 10-year completion time only reach the end of their standard duration in 2026, after the data end, and entered the “end of standard duration” rate with zero dropouts and all their entrants in the denominator, which pulled the rate down. These programmes are now left out of that measurement (shown as “—”), and their entrants leave the denominator. National effect: 54.65 % → 54.68 % in the 2017 class; the 2016 class is unchanged.</td></tr>'),
    ('        <tr><td><strong>v2.13.0</strong></td><td>2026-12-11</td><td><strong>Evasão: turmas de 2010 a 2021.</strong> A página <a href="evasao.html" style="color:var(--accent);font-weight:700;">Evasão por curso (INEP)</a> passa de 2 para 12 turmas de ingresso, cada uma acompanhada até o último ano da sua edição dos Indicadores de Trajetória do INEP: 10 anos nas turmas de 2010 a 2016 (2010 até 2019, …, 2016 até 2025) e menos nas mais recentes (2021: 5 anos). “Turma de ingresso” vira uma lista de caixas: marque uma turma ou várias (as contagens são somadas). Ao marcar uma turma com limitação (2010–2012 e 2018–2021), uma janela curta mostra as ressalvas dela, com os números da turma (cobertura menor, acompanhamento curto, taxa no prazo parcial, pandemia), e só fecha pelo botão Entendi. O momento “até 2025” passa a se chamar “fim do acompanhamento”. Cada turma fica num arquivo próprio, baixado só quando marcada. Em todas as 12 turmas, a conta reproduz a TDA e a TCA do INEP curso a curso.</td></tr>',
     '        <tr><td><strong>v2.13.0</strong></td><td>2026-12-11</td><td><strong>Dropout: 2010 to 2021 entering classes.</strong> The <a href="evasao.html" style="color:var(--accent);font-weight:700;">Dropout by programme (INEP)</a> page goes from 2 to 12 entering classes, each followed up to the last year of its edition of INEP’s Trajectory Indicators: 10 years for the 2010 to 2016 classes (2010 up to 2019, …, 2016 up to 2025) and fewer for the most recent ones (2021: 5 years). “Entering class” becomes a list of checkboxes: tick one class or several (their counts are added up). Ticking a class with limitations (2010–2012 and 2018–2021) opens a short window with its caveats, using the class’s own figures (lower coverage, short follow-up, partial rate at the end of standard duration, pandemic), which only closes with the Got it button. The “up to 2025” point is now called “end of follow-up”. Each class lives in its own file, downloaded only when ticked. In all 12 classes, the computation reproduces INEP’s TDA and TCA programme by programme.</td></tr>'),
    ('        <tr><td><strong>v2.13.1</strong></td><td>2026-12-11</td><td><strong>Observação sobre o prazo.</strong> A janela de metodologia da evasão (botão 🚪 da barra lateral) explica que o prazo registrado pelo INEP costuma ser um ano maior que a duração usual do curso (Física: 5 anos; Direito e Engenharia Civil: 6; Medicina: 7), o que dá à turma um ano a mais na medida no fim do prazo. Exemplo: Física, turma de 2016: formatura prevista no fim de 2019, fim do prazo do INEP em 2020.</td></tr>',
     '        <tr><td><strong>v2.13.1</strong></td><td>2026-12-11</td><td><strong>Note on standard duration.</strong> The dropout methodology window (sidebar 🚪 button) explains that the duration INEP records is usually one year longer than the programme’s usual length (Physics: 5 years; Law and Civil Engineering: 6; Medicine: 7), which gives the class one extra year in the measurement at the end of standard duration. Example: Physics, 2016 class: expected graduation at the end of 2019, INEP’s end of standard duration in 2020.</td></tr>'),
    ('        <tr><td><strong>v2.13.2</strong></td><td>2026-12-11</td><td><strong>Correção: erro ao abrir a Evasão depois da atualização.</strong> Quem já tinha aberto a página na v2.12 podia ver “Erro ao carregar dados/evasao.json”: o navegador entregava o arquivo de dados guardado da versão anterior, em outro formato. Agora a página pede os dados com a versão no endereço (cada versão nova baixa os seus) e, se mesmo assim chegar um arquivo antigo, baixa de novo sem cache.</td></tr>',
     '        <tr><td><strong>v2.13.2</strong></td><td>2026-12-11</td><td><strong>Fix: error when opening Dropout after the update.</strong> Users who had opened the page in v2.12 could see “Error loading dados/evasao.json”: the browser served the stored data file of the previous version, in another format. The page now requests the data with the version in the address (each new version downloads its own) and, if an old file still arrives, downloads it again without cache.</td></tr>'),
    ('        <tr><td><strong>v2.13.3</strong></td><td>2026-12-11</td><td><strong>Créditos nas exportações da Evasão.</strong> O relatório TXT, o CSV e os gráficos PNG da página de Evasão passam a levar a autoria e a fonte, como os do painel, das Estatísticas e do Censo: rodapé “Prof. David L. Azevedo | MAPA-GR v…”, fonte do INEP e portal no TXT; duas linhas de cabeçalho (#) no CSV; e uma faixa de rodapé com autor, versão e fonte em cada PNG.</td></tr>',
     '        <tr><td><strong>v2.13.3</strong></td><td>2026-12-11</td><td><strong>Credits in the Dropout exports.</strong> The TXT report, the CSV and the PNG charts of the Dropout page now carry the authorship and the source, like those of the dashboard, Statistics and Census: a “Prof. David L. Azevedo | MAPA-GR v…” footer, INEP source and portal in the TXT; two header lines (#) in the CSV; and a footer strip with author, version and source in each PNG.</td></tr>'),
    ('        <tr><td><strong>v2.13.4</strong></td><td>2026-12-11</td><td><strong>Créditos nos gráficos do Censo.</strong> Os PNG exportados pela página Censo Ed. Superior ganham a mesma faixa de rodapé dos da Evasão, com autor, versão e fonte (“Prof. David L. Azevedo | MAPA-GR Censo v… | Fonte: INEP — Portal de Dados Abertos”).</td></tr>',
     '        <tr><td><strong>v2.13.4</strong></td><td>2026-12-11</td><td><strong>Credits on the Census charts.</strong> The PNGs exported by the Higher Education Census page get the same footer strip as the Dropout ones, with author, version and source (“Prof. David L. Azevedo | MAPA-GR Censo v… | Source: INEP — Open Data Portal”).</td></tr>'),
    ('        <tr><td><strong>v2.13.5</strong></td><td>2026-12-11</td><td><strong>Números dos eixos do Censo no formato brasileiro.</strong> Os eixos e rótulos dos gráficos da página Censo Ed. Superior seguiam o idioma do navegador e podiam mostrar 9,000,000 na página em português; agora mostram 9.000.000 (na página em inglês, 9,000,000).</td></tr>',
     '        <tr><td><strong>v2.13.5</strong></td><td>2026-12-11</td><td><strong>Census axis numbers in the page language.</strong> The axes and labels of the Higher Education Census charts followed the browser language and could show 9.000.000 on the English page; they now show 9,000,000 (on the Portuguese page, 9.000.000).</td></tr>'),
    ('        <tr><td><strong>v2.14.0</strong></td><td>2026-12-12</td><td><strong>Evasão: aba “Menor evasão”.</strong> A página <a href="evasao.html" style="color:var(--accent);font-weight:700;">Evasão por curso (INEP)</a> ganha uma aba com as áreas e os cursos em que menos alunos desistem: ranking por área de avaliação ou por nome do curso, os 3 primeiros cursos de cada grande área e a lista de cursos, com CSV próprio. Por padrão soma as turmas de 2013 a 2017, porque a taxa de uma turma só oscila muito, e só lista cursos com pelo menos 100 ingressantes e no máximo 10 % deles ainda matriculados. Duas marcas pedem cuidado na leitura: ‡ formatura precoce (mais da metade dos concluintes até a metade do prazo, sinal de aluno que entra com estudos já feitos) e † turma com 30 ou mais ingressantes e nenhum desistente.</td></tr>',
     '        <tr><td><strong>v2.14.0</strong></td><td>2026-12-12</td><td><strong>Dropout: “Lowest dropout” tab.</strong> The <a href="evasao.html" style="color:var(--accent);font-weight:700;">Dropout by programme (INEP)</a> page gets a tab with the areas and programmes where the fewest students drop out: ranking by assessment area or by programme name, the top 3 programmes of each broad field and the list of programmes, with its own CSV. By default it adds up the 2013 to 2017 entering classes, because the rate of a single class fluctuates a lot, and only lists programmes with at least 100 entrants and at most 10% of them still enrolled. Two marks call for careful reading: ‡ early graduation (more than half of the graduates by the midpoint of the standard duration, a sign of students who enter with previous studies) and † a class with 30 or more entrants and no dropouts.</td></tr>'),
    ('        <tr><td><strong>v2.16.1</strong></td><td>2026-12-16</td><td><strong>Revisão da página Censo e da aba Menor evasão, conferidas com os microdados do INEP.</strong> (1) <strong>Vagas e inscritos do EAD</strong>: de 2017 a 2024 o INEP os informa sem UF, e a página os deixava de fora (17 a 19 milhões de vagas por ano em 2021–2024); a série dava um salto falso em 2025. Agora entram na UF da sede da instituição, em todos os anos. (2) <strong>Categoria administrativa</strong>: o filtro só mudava as abas Top IES e Cat. Administrativa; agora vale em toda a página, e o de Grande Área passa a valer também nessas duas. (3) <strong>Cursos sem grau</strong> (área básica de ingresso e sequenciais, 28 a 64 mil matrículas por ano) e polos no exterior (até 2,8 mil) deixam de ser descartados: com todos os filtros marcados, os números são os totais nacionais. (4) A categoria <strong>Especial</strong> conta como pública, como no INEP. (5) Cor/raça ganha a fatia “Não declarada” (15 % a 26 % das matrículas). (6) As cotas por tipo viram barras: os tipos se sobrepõem, e a rosca somava mais que o total. (7) Top IES cobre todas as instituições em todos os anos, com UF e região pela sede. (8) O crescimento por região mostra o período certo; a linha dos gráficos não é mais suavizada. (9) <strong>Menor evasão</strong>: contagens, taxas, marcas e ordem conferem com as planilhas do INEP; quatro nomes de curso com duas grafias, que dividiam o ranking por nome, foram unificados.</td></tr>\n',
     '        <tr><td><strong>v2.16.1</strong></td><td>2026-12-16</td><td><strong>Review of the Census page and of the Lowest dropout tab, checked against INEP microdata.</strong> (1) <strong>Places and applicants in distance learning</strong>: from 2017 to 2024 INEP reports them without a state, and the page left them out (17 to 19 million places a year in 2021–2024); the series made a false jump in 2025. They now count in the state of the institution’s main campus, in every year. (2) <strong>Administrative category</strong>: the filter changed only the Top IES and Admin. category tabs; it now applies to the whole page, and the Broad field filter now applies to those two tabs as well. (3) <strong>Programmes without a degree type</strong> (basic-cycle entry and short sequential programmes, 28 to 64 thousand enrolments a year) and centres abroad (up to 2.8 thousand) are no longer discarded: with every filter ticked, the numbers are the national totals. (4) The <strong>Special</strong> category counts as public, as in INEP. (5) Colour/race gains a “Not declared” slice (15% to 26% of enrolments). (6) Quotas by type become bars: the types overlap, and the doughnut added up to more than the total. (7) Top IES covers every institution in every year, with state and region taken from the main campus. (8) Growth by region shows the right period; the chart lines are no longer smoothed. (9) <strong>Lowest dropout</strong>: counts, rates, marks and order match INEP’s spreadsheets; four programme names with two spellings, which split the ranking by name, were merged.</td></tr>\n'),
    ('        <tr><td><strong>v2.16.0</strong></td><td>2026-12-16</td><td><strong>Ciclo 2019.</strong> Entram os <strong>8.368 cursos</strong> do CPC 2019 do INEP (Engenharias, Arquitetura, Saúde, Agrárias, Biomedicina e 6 áreas de tecnólogo), com Enade, IDD, componentes e CPC; 179 saíram sem conceito. As Agrárias passam a ter dois ciclos, e as Engenharias, três (2017, 2019 e 2023). São <strong>605 cursos</strong> que não apareciam em nenhum outro ciclo e 11 instituições novas: a base passa a <strong>35.449 cursos</strong>, <strong>69.821 avaliações</strong> e 2.604 instituições. A página Evasão passa a 34.353 cursos. Enade, IDD e insumos de 2019 vêm da planilha do CPC, com 3 casas decimais; podem diferir em até 0,001 da planilha do Enade. Nenhum registro dos outros ciclos mudou.</td></tr>',
     '        <tr><td><strong>v2.16.0</strong></td><td>2026-12-16</td><td><strong>The 2019 cycle.</strong> Added: the <strong>8,368 programmes</strong> of INEP’s 2019 CPC (engineering, architecture, health, agricultural sciences, biomedicine and 6 technologist fields), with Enade, IDD, components and CPC; 179 came out with no score. Agricultural sciences now have two cycles, and engineering three (2017, 2019 and 2023). <strong>605 programmes</strong> appeared in no other cycle, and 11 institutions are new: the database now has <strong>35,449 programmes</strong>, <strong>69,821 assessments</strong> and 2,604 institutions. The Dropout page now covers 34,353 programmes. The 2019 Enade, IDD and components come from the CPC spreadsheet, with 3 decimal places; they may differ by up to 0.001 from the Enade spreadsheet. No record from the other cycles changed.</td></tr>'),
    ('        <tr><td><strong>v2.15.1</strong></td><td>2026-12-16</td><td><strong>Revisão crítica da base, conferida registro a registro com as planilhas do INEP.</strong> (1) <strong>CPC 2018</strong>: o aplicativo dizia que o INEP não o havia publicado. Foi publicado em 2019. Os <strong>8.821 cursos</strong> do ciclo passam a ter a faixa CPC verdadeira (8.520 com CPC contínuo; 301 sem conceito) e os componentes; até a v2.15.0 aparecia no lugar a faixa ENADE, diferente da faixa CPC em <strong>4.270 cursos</strong>. (2) <strong>Evasão × CPC</strong>: 6.783 cursos usavam a faixa ENADE como se fosse CPC; agora só entra CPC. A página passa a incluir também os cursos que chegaram na v2.15.0 (33.752 no total). As taxas de evasão não mudam. (3) <strong>Comparador</strong>: cada curso vale pelo ciclo mais recente com CPC, escolhido antes das faixas mínimas. Antes, um curso abaixo do mínimo podia voltar pela faixa ENADE ou por um CPC antigo, e o mesmo curso podia ocupar duas posições do TOP 10. A faixa ENADE de ciclo sem CPC passa a vir marcada com <sup>E</sup>. (4) <strong>Cursos e avaliações</strong>: a base tem <strong>34.844 cursos</strong> e <strong>61.453 avaliações</strong> (um curso conta uma vez por ciclo); os textos chamavam as avaliações de cursos. (5) A Ajuda passa a dizer que o ciclo 2019 não está na base, e números desatualizados dela foram corrigidos.</td></tr>',
     '        <tr><td><strong>v2.15.1</strong></td><td>2026-12-16</td><td><strong>Critical review of the database, checked record by record against INEP’s spreadsheets.</strong> (1) <strong>2018 CPC</strong>: the app said INEP had not published it. It was published in 2019. The <strong>8,821 programmes</strong> in that cycle now have their true CPC band (8,520 with a continuous CPC; 301 with no score) and the components; up to v2.15.0 the ENADE band was shown instead, and it differed from the CPC band in <strong>4,270 programmes</strong>. (2) <strong>Dropout × CPC</strong>: 6,783 programmes used the ENADE band as if it were the CPC; now only the CPC is used. The page also takes in the programmes added in v2.15.0 (33,752 in total). The dropout rates do not change. (3) <strong>Comparator</strong>: each programme is represented by its most recent cycle with a CPC, chosen before the minimum bands are applied. Before, a programme below the minimum could come back through the ENADE band or an old CPC, and the same programme could take two places in the TOP 10. The ENADE band of a cycle with no CPC is now marked <sup>E</sup>. (4) <strong>Programmes and assessments</strong>: the database has <strong>34,844 programmes</strong> and <strong>61,453 assessments</strong> (a programme counts once per cycle); the texts called the assessments programmes. (5) The Help now states that the 2019 cycle is not in the database, and outdated figures in it were corrected.</td></tr>'),
    ('        <tr><td><strong>v2.15.0</strong></td><td>2026-12-16</td><td><strong>Enade 2025 dos bacharelados e tecnólogos e Enamed 2026.</strong> Entram <strong>8.711 cursos</strong> do Enade 2025 (9 áreas de bacharelado, entre elas Administração, Direito e Psicologia, e 8 de tecnólogo; INEP, 10/12/2026) e os <strong>352 cursos de Medicina do Enamed 2026</strong> (INEP, 16/12/2026), que abre o ciclo 2026. A base passa a <strong>61.453 cursos</strong> e 2.593 instituições. O ciclo 2025 tem agora <strong>dois modelos</strong>: bacharelados e tecnólogos saem com <strong>nota contínua</strong> (0 a 5), como em 2018; licenciaturas e Medicina, com o percentual de concluintes igual ou acima do padrão. O aplicativo separa os dois nos avisos e na Distribuição por Faixa. Nenhum dos dois conjuntos tem CPC ou IDD, ainda não publicados. No CSV do Painel, a coluna <code>pct_concl_acima_padrao_2025</code> passa a se chamar <code>pct_concl_acima_padrao</code>. A página Evasão não mudou: ainda não inclui os cursos que entram na base nesta versão. Nenhum registro dos ciclos anteriores mudou.</td></tr>',
     '        <tr><td><strong>v2.15.0</strong></td><td>2026-12-16</td><td><strong>2025 Enade for bachelor and technologist programmes, and Enamed 2026.</strong> Added: <strong>8,711 programmes</strong> from the 2025 Enade (9 bachelor fields, including Administração, Direito and Psicologia, and 8 technologist fields; INEP, 10 December 2026) and the <strong>352 Medicine programmes of Enamed 2026</strong> (INEP, 16 December 2026), which opens the 2026 cycle. The database now has <strong>61,453 programmes</strong> and 2,593 institutions. The 2025 cycle now holds <strong>two models</strong>: bachelor and technologist programmes have a <strong>continuous score</strong> (0 to 5), as in 2018; teacher-education degrees and Medicine have the percentage of graduates at or above the standard. The application separates the two in its notes and in the Distribution by band chart. Neither set has a CPC or IDD, which are not published yet. In the Dashboard CSV, the column <code>pct_concl_acima_padrao_2025</code> is now <code>pct_concl_acima_padrao</code>. The Dropout page has not changed: it does not yet include the programmes added to the database in this version. No record from earlier cycles has changed.</td></tr>'),
    ('        <tr><td><strong>v2.14.1</strong></td><td>2026-12-12</td><td><strong>Menor evasão: marca § de entrada indireta.</strong> Na aba “Menor evasão”, a marca § mostra os cursos em que metade ou mais dos ingressantes da turma não consta como ingressante do curso no Censo do ano de entrada: em geral chegaram depois de um ciclo comum (Área Básica de Ingresso) ou por outro código. Quem saiu antes disso não é contado pelo INEP, e a evasão parece menor do que é. Uma caixa permite ocultar esses cursos, e o CSV ganha a coluna <code>entrada_indireta</code>. As taxas não mudam.</td></tr>',
     '        <tr><td><strong>v2.14.1</strong></td><td>2026-12-12</td><td><strong>Lowest dropout: § mark for indirect entry.</strong> In the “Lowest dropout” tab, the § mark shows the programmes in which half or more of the entrants in the class are not recorded as entrants of the programme in the Census of their entry year: most arrived after a common first cycle (Área Básica de Ingresso) or under another code. INEP does not count those who left before that, so dropout looks lower than it is. A checkbox hides these programmes, and the CSV gets the <code>entrada_indireta</code> column. The rates do not change.</td></tr>'),
]


# ==========================================================================
# evasao.html — Evasao por curso (Indicadores de Trajetoria do INEP), v2.12.0.
# Os textos do JS ficam todos no objeto T, um por linha; no HTML, entidades.
# Nenhuma traducao que vai para string JS usa apostrofe (ver I18N.md).
# ==========================================================================
_EVASAO_META_PT = ("Taxas de desistência, conclusão e permanência dos cursos de graduação brasileiros, "
                   "pelos Indicadores de Trajetória do INEP (ingressantes de 2010 a 2021, acompanhados por até 10 anos).")
_EVASAO_META_EN = ("Dropout, completion and retention rates of Brazilian undergraduate programmes, from "
                   "INEP Trajectory Indicators (2010 to 2021 entrants, followed for up to 10 years).")
EVASAO = [
    # ------------------------------------------------------------------ <head>
    ("<title>MAPA-GR — Evasão por curso (INEP, turmas de 2010 a 2021)</title>",
     "<title>MAPA-GR — Dropout by programme (INEP, 2010 to 2021 entering classes)</title>"),
    ('content="MAPA-GR — Evasão por curso (INEP, turmas de 2010 a 2021)">',
     'content="MAPA-GR — Dropout by programme (INEP, 2010 to 2021 entering classes)">', 2),
    (_EVASAO_META_PT, _EVASAO_META_EN, 3),
    # --------------------------------------------------------------- cabecalho
    ('aria-label="Abrir filtros">&#9776;</button>', 'aria-label="Open filters">&#9776;</button>'),
    ("<h1><span>MAPA-GR</span> &#8212; Evas&#227;o por curso (INEP)</h1>",
     "<h1><span>MAPA-GR</span> &#8212; Dropout by programme (INEP)</h1>"),
    ("            &#8592; Voltar\n", "            &#8592; Back\n"),
    # ------------------------------------------------------------ barra lateral
    ("<h3>&#128682; Evas&#227;o INEP</h3>", "<h3>&#128682; INEP dropout</h3>"),
    ("Fonte: <strong>INEP &#8212; Indicadores de Trajet&#243;ria da Educa&#231;&#227;o Superior</strong>. "
     "Cada turma de ingressantes &#233; acompanhada, curso a curso, por at&#233; 10 anos (at&#233; 2019 a 2025, conforme a turma).</p>",
     "Source: <strong>INEP &#8212; Higher Education Trajectory Indicators</strong>. "
     "Each entering class is followed, programme by programme, for up to 10 years (up to 2019 to 2025, depending on the class).</p>"),
    ("No recorte por curso, quem <strong>troca de curso</strong>, mesmo na mesma institui&#231;&#227;o, "
     "conta como desistente: a taxa mede a sa&#237;da do curso, n&#227;o necessariamente do ensino superior.</p>",
     "At programme level, a student who <strong>switches programme</strong>, even within the same institution, "
     "counts as a dropout: the rate measures leaving the programme, not necessarily leaving higher education.</p>"),
    ("<h3>Turma de ingresso</h3>", "<h3>Entering class</h3>"),
    ("onclick=\"grupoTodos('.turma-chk', true)\" style=\"flex:1;padding:3px;font-size:10px;border:1px solid var(--borda);background:#F0F2F5;border-radius:3px;cursor:pointer;\">Todas</button>",
     "onclick=\"grupoTodos('.turma-chk', true)\" style=\"flex:1;padding:3px;font-size:10px;border:1px solid var(--borda);background:#F0F2F5;border-radius:3px;cursor:pointer;\">All</button>"),
    ("onclick=\"grupoTodos('.turma-chk', false)\" style=\"flex:1;padding:3px;font-size:10px;border:1px solid var(--borda);background:#F0F2F5;border-radius:3px;cursor:pointer;\">Nenhuma</button>",
     "onclick=\"grupoTodos('.turma-chk', false)\" style=\"flex:1;padding:3px;font-size:10px;border:1px solid var(--borda);background:#F0F2F5;border-radius:3px;cursor:pointer;\">None</button>"),
    ("Entre par&#234;nteses, o &#250;ltimo ano acompanhado e os anos de acompanhamento. Marcando mais de uma turma, as contagens s&#227;o somadas.</p>",
     "In brackets, the last year followed and the years of follow-up. If you tick more than one class, their counts are added up.</p>"),
    ("<h3>Momento da medida</h3>", "<h3>Point of measurement</h3>"),
    ('value="fim" checked> Fim do acompanhamento (taxa final)</label>', 'value="fim" checked> End of follow-up (final rate)</label>'),
    ('value="prazo"> Fim do prazo do curso</label>', 'value="prazo"> End of standard duration</label>'),
    ('value="ano1"> Fim do 1&#186; ano</label>', 'value="ano1"> End of 1st year</label>'),
    ("<h3>Grande &#193;rea</h3>", "<h3>Broad field</h3>"),
    ('cursor:pointer;">Todos</button>', 'cursor:pointer;">All</button>', 2),
    ('cursor:pointer;">Nenhum</button>', 'cursor:pointer;">None</button>', 2),
    ("<h3>&#193;rea de avalia&#231;&#227;o (Enade)</h3>", "<h3>Assessment area (Enade)</h3>"),
    ('<option value="">Todas as &#225;reas</option>', '<option value="">All areas</option>'),
    ("<h3>Grau Acad&#234;mico</h3>", "<h3>Degree type</h3>"),
    ('class="grau-chk" value="1" checked> Bacharelado</label>', 'class="grau-chk" value="1" checked> Bachelor</label>'),
    ('class="grau-chk" value="2" checked> Licenciatura</label>', 'class="grau-chk" value="2" checked> Teaching degree</label>'),
    ('class="grau-chk" value="3" checked> Tecnol&#243;gico</label>', 'class="grau-chk" value="3" checked> Technologist</label>'),
    ("<h3>Modalidade</h3>", "<h3>Delivery mode</h3>"),
    ('class="mod-chk" value="1" checked> Presencial</label>', 'class="mod-chk" value="1" checked> On campus</label>'),
    ('class="mod-chk" value="2" checked> A dist&#226;ncia (EAD)</label>', 'class="mod-chk" value="2" checked> Distance learning</label>'),
    ("<h3>Regi&#227;o</h3>", "<h3>Region</h3>"),
    ('value="N" checked> Norte</label>', 'value="N" checked> North</label>'),
    ('value="NE" checked> Nordeste</label>', 'value="NE" checked> Northeast</label>'),
    ('value="CO" checked> Centro-Oeste</label>', 'value="CO" checked> Central-West</label>'),
    ('value="SE" checked> Sudeste</label>', 'value="SE" checked> Southeast</label>'),
    ('value="S" checked> Sul</label>', 'value="S" checked> South</label>'),
    ("<h3>UF</h3>", "<h3>State</h3>"),
    ("<h3>Categoria Administrativa</h3>", "<h3>Institution type</h3>"),
    ("<h3>&#128269; Buscar por sigla da IES</h3>", "<h3>&#128269; Search by institution acronym</h3>"),
    ('id="searchEnabled"> Filtrar por sigla</label>', 'id="searchEnabled"> Filter by acronym</label>'),
    ('placeholder="ex: USP, UFRJ, UNB"', 'placeholder="e.g. USP, UFRJ, UNB"'),
    ("<h3>M&#237;nimo de ingressantes</h3>", "<h3>Minimum entrants</h3>"),
    ("Vale para a lista de cursos, para a correla&#231;&#227;o com o CPC e para os grupos das tabelas: "
     "turma pequena d&#225; taxa inst&#225;vel (aparece &#8212;).</p>",
     "Applies to the programme list, the correlation with the CPC and the groups in the tables: "
     "a small class gives an unstable rate (shown as &#8212;).</p>"),
    ('onclick="atualizar()">Atualizar Estat&#237;sticas</button>', 'onclick="atualizar()">Update statistics</button>'),
    ('onclick="marcarTodos()">Marcar todos</button>', 'onclick="marcarTodos()">Select all</button>'),
    ("<h3>&#128230; Exportar</h3>", "<h3>&#128230; Export</h3>"),
    ('onclick="exportCSV()">Exportar CSV (cursos)</button>', 'onclick="exportCSV()">Export CSV (programmes)</button>'),
    ('onclick="exportReport()">Relat&#243;rio TXT</button>', 'onclick="exportReport()">TXT report</button>'),
    ('background:#FF9800;">Gr&#225;ficos PNG (aba aberta)</button>', 'background:#FF9800;">PNG charts (open tab)</button>'),
    ("margin-top:16px;\">&#128200; Painel Principal</button>", "margin-top:16px;\">&#128200; Main dashboard</button>"),
    ("margin-top:4px;\">? Ajuda / Documenta&#231;&#227;o</button>", "margin-top:4px;\">? Help / Documentation</button>"),
    ('title="Pedir um ajuste, apontar um dado errado ou sugerir uma melhoria">&#128161; Sugerir melhoria</button>',
     'title="Request a fix, report wrong data or suggest an improvement">&#128161; Suggest an improvement</button>'),
    # ---------------------------------------------------------------- corpo
    ('<p id="loadingMsg">Carregando os Indicadores de Trajet&#243;ria do INEP...</p>',
     '<p id="loadingMsg">Loading INEP Trajectory Indicators...</p>'),
    ('data-sec="sec-geral">Vis&#227;o geral</div>', 'data-sec="sec-geral">Overview</div>'),
    ('data-sec="sec-recorte">Por recorte</div>', 'data-sec="sec-recorte">By breakdown</div>'),
    ('data-sec="sec-cpc">Evas&#227;o &#215; CPC</div>', 'data-sec="sec-cpc">Dropout &#215; CPC</div>'),
    ('data-sec="sec-cursos">Cursos</div>', 'data-sec="sec-cursos">Programmes</div>'),
    ('<h2 id="tituloRecorte">Taxas por recorte</h2>', '<h2 id="tituloRecorte">Rates by breakdown</h2>'),
    ('<label style="font-size:12px;">Agrupar por:', '<label style="font-size:12px;">Group by:'),
    ('<option value="ga">Grande &#225;rea</option>', '<option value="ga">Broad field</option>'),
    ('<option value="ar">&#193;rea de avalia&#231;&#227;o</option>', '<option value="ar">Assessment area</option>'),
    ('<option value="reg">Regi&#227;o</option>', '<option value="reg">Region</option>'),
    ('<option value="uf">UF</option>', '<option value="uf">State</option>'),
    ('<option value="ct">Categoria administrativa</option>', '<option value="ct">Institution type</option>'),
    ('<option value="grau">Grau acad&#234;mico</option>', '<option value="grau">Degree type</option>'),
    ('<option value="mod">Modalidade</option>', '<option value="mod">Delivery mode</option>'),
    ('<option value="ies">Institui&#231;&#227;o (IES)</option>', '<option value="ies">Institution</option>'),
    ('<span id="statusLeft">Carregando...</span>', '<span id="statusLeft">Loading...</span>'),
    ("MAPA-GR v2.16.1 &#8212; Evas&#227;o INEP | Prof.", "MAPA-GR v2.16.1 &#8212; INEP dropout | Prof."),
    # ------------------------------------------- aba Menor evasao (v2.14.0)
    ("    mnGrupos: 'Menor desistência por {g}',",
     "    mnGrupos: 'Lowest dropout by {g}',"),
    ("    mnNome: 'nome do curso',",
     "    mnNome: 'programme name',"),
    ("    mnTop15: 'O gráfico mostra os 15 grupos com menor desistência; a tabela traz os {n} grupos com pelo menos {m} ingressantes.',",
     "    mnTop15: 'The chart shows the 15 groups with the lowest dropout; the table lists the {n} groups with at least {m} entrants.',"),
    ("    mnSemGrupo: 'Nenhum grupo com pelo menos {m} ingressantes neste recorte. Diminua o mínimo por grupo.',",
     "    mnSemGrupo: 'No group with at least {m} entrants in this selection. Lower the minimum per group.',"),
    ("    mnBase: 'No recorte inteiro, a desistência é de {d} ({n} ingressantes).',",
     "    mnBase: 'Over the whole selection, dropout is {d} ({n} entrants).',"),
    ("    mnTop3: 'Os 3 cursos com menor desistência em cada grande área',",
     "    mnTop3: 'The 3 programmes with the lowest dropout in each broad field',"),
    ("    mnLista: 'Cursos com menor desistência',",
     "    mnLista: 'Programmes with the lowest dropout',"),
    ("    mnListaNota: '{n} cursos atendem aos critérios: pelo menos {m} ingressantes nas turmas somadas e no máximo {p} ainda matriculados. A tabela mostra os {k} primeiros; o CSV traz todos.',",
     "    mnListaNota: '{n} programmes meet the criteria: at least {m} entrants over the classes added up and at most {p} still enrolled. The table shows the first {k}; the CSV has them all.',"),
    ("    mnSemMed: 'Medicina está oculta nas listas de cursos.',",
     "    mnSemMed: 'Medicine is hidden from the programme lists.',"),
    ("    mnSemCurso: 'Nenhum curso atende aos critérios neste recorte.',",
     "    mnSemCurso: 'No programme meets the criteria in this selection.',"),
    ("    mnBotao: 'Exportar CSV (menor evasão)',",
     "    mnBotao: 'Export CSV (lowest dropout)',"),
    ("    mnMarcas: 'Marcas',",
     "    mnMarcas: 'Marks',"),
    ("    mnCedoT: 'Formatura precoce (cursos de 5 anos ou mais): mais da metade dos concluintes se formou até a metade do prazo',",
     "    mnCedoT: 'Early graduation (programmes of 5 years or more): more than half of the graduates finished by the midpoint of the standard duration',"),
    ("    mnZeroT: 'Turma com 30 ou mais ingressantes e nenhum desistente',",
     "    mnZeroT: 'Class with 30 or more entrants and no dropouts',"),
    ("    mnIndT: 'Entrada indireta: metade ou mais dos ingressantes não entrou diretamente no curso; a evasão parece menor do que é',",
     "    mnIndT: 'Indirect entry: half or more of the entrants did not enter the programme directly; dropout looks lower than it is',"),
    ("    mnCsv: 'Menor evasão',",
     "    mnCsv: 'Lowest dropout',"),
    ('data-sec="sec-menor">Menor evas&#227;o</div>',
     'data-sec="sec-menor">Lowest dropout</div>'),
    ('<h2>Onde a evas&#227;o &#233; menor</h2>',
     '<h2>Where dropout is lowest</h2>'),
    ('<label>Turmas somadas:',
     '<label>Classes added up:'),
    ('selected>2013 a 2017 (recomendado)</option>',
     'selected>2013 to 2017 (recommended)</option>'),
    ('<option value="2010-2017">2010 a 2017</option>',
     '<option value="2010-2017">2010 to 2017</option>'),
    ('<option value="2010-2012">2010 a 2012</option>',
     '<option value="2010-2012">2010 to 2012</option>'),
    ('<option value="2016-2017">2016 e 2017</option>',
     '<option value="2016-2017">2016 and 2017</option>'),
    ('M&#237;n. de ingressantes por grupo:',
     'Min. entrants per group:'),
    ('M&#237;n. por curso:',
     'Min. per programme:'),
    ('M&#225;x. ainda matriculados (%):',
     'Max. still enrolled (%):'),
    ('Ocultar Medicina nas listas de cursos</label>',
     'Hide Medicine from the programme lists</label>'),
    ('Ocultar cursos com formatura precoce (&#8225;)</label>',
     'Hide programmes with early graduation (&#8225;)</label>'),
    ('Ocultar cursos com entrada indireta (&#167;)</label>',
     'Hide programmes with indirect entry (&#167;)</label>'),
    ('Esta aba tem turmas e m&#237;nimos pr&#243;prios e mede sempre no fim do acompanhamento. Os demais filtros do menu (&#225;rea, grau, modalidade, regi&#227;o, UF, categoria e sigla) valem aqui. As turmas de 2018 a 2021 ficam de fora: parte dos alunos ainda est&#225; matriculada, e a evas&#227;o parece menor do que ser&#225;.</p>',
     'This tab has its own classes and minimums and always measures at the end of follow-up. The other filters in the menu (field, area, degree, mode, region, state, institution type and acronym) apply here. The 2018 to 2021 classes are left out: some of their students are still enrolled, so dropout looks lower than it will be.</p>'),
    ('<strong>Evas&#227;o baixa n&#227;o &#233; prova de qualidade.</strong> Sele&#231;&#227;o na entrada, perfil dos alunos e forma de ingresso pesam muito. <strong>&#8225;</strong> Formatura precoce (s&#243; cursos com prazo de 5 anos ou mais): mais da metade dos concluintes se formou at&#233; a metade do prazo do curso, sinal de que muitos entram com estudos j&#225; feitos (segundo ciclo depois de um bacharelado interdisciplinar, segunda habilita&#231;&#227;o, aproveitamento de cr&#233;ditos). <strong>&#8224;</strong> Ao menos uma das turmas, com 30 ou mais ingressantes, n&#227;o registra nenhum desistente: &#233; raro, e vale conferir o registro com a institui&#231;&#227;o. <strong>&#167;</strong> Entrada indireta: metade ou mais dos ingressantes da turma n&#227;o consta como ingressante do curso no Censo do ano de entrada. Em geral chegaram depois de um ciclo comum (&#193;rea B&#225;sica de Ingresso) ou por outro c&#243;digo de curso. Quem saiu antes disso n&#227;o &#233; contado, e a evas&#227;o do curso parece menor do que &#233;.</div>',
     '<strong>Low dropout is no proof of quality.</strong> Entrance selection, student profile and form of admission weigh heavily. <strong>&#8225;</strong> Early graduation (only programmes of 5 years or more): more than half of the graduates finished by the midpoint of the standard duration, a sign that many enter with previous studies (second cycle after an interdisciplinary bachelor, second qualification, credit transfer). <strong>&#8224;</strong> At least one of the classes, with 30 or more entrants, records no dropouts: this is rare, and the record is worth checking with the institution. <strong>&#167;</strong> Indirect entry: half or more of the entrants in the class are not recorded as entrants of the programme in the Census of their entry year. Most arrived after a common first cycle (&#193;rea B&#225;sica de Ingresso) or under another programme code. Those who left before that are not counted, so dropout looks lower than it is.</div>'),
    # ------------------------------------------------------------------- JS
    ("const LOC = 'pt-BR';", "const LOC = 'en-US';"),
    ("    erroCarga: 'Erro ao carregar dados/evasao.json: ',", "    erroCarga: 'Error loading dados/evasao.json: ',"),
    ("    status: 'cursos com trajetória carregados',", "    status: 'programmes with trajectory data loaded',"),
    ("    semCursos: 'Nenhum curso no recorte. Marque mais filtros e clique em Atualizar.',",
     "    semCursos: 'No programme in this selection. Tick more filters and click Update.',"),
    ("    cursos: 'Cursos',", "    cursos: 'Programmes',"),
    ("    ingressantes: 'Ingressantes',", "    ingressantes: 'Entrants',"),
    ("    desist: 'Desistência',", "    desist: 'Dropout',"),
    ("    concl: 'Conclusão',", "    concl: 'Completion',"),
    ("    perm: 'Ainda matriculados',", "    perm: 'Still enrolled',"),
    ("    desist1: 'Desistência no 1º ano',", "    desist1: 'Dropout in 1st year',"),
    ("    desistP: 'Desistência no prazo',", "    desistP: 'Dropout by standard duration',"),
    ("    desistF: 'Desistência no fim do acompanhamento',", "    desistF: 'Dropout at the end of follow-up',"),
    ("    conclF: 'Conclusão no fim do acompanhamento',", "    conclF: 'Completion at the end of follow-up',"),
    ("    turma: 'Turma',", "    turma: 'Entering class',"),
    ("    momento: 'Momento',", "    momento: 'Point of measurement',"),
    ("    mFim: 'no fim do acompanhamento',", "    mFim: 'at the end of follow-up',"),
    ("    ate: ' a ',", "    ate: ' to ',"),
    ("    turmaRot: '{a} (até {r} · {n} anos)',", "    turmaRot: '{a} (up to {r} · {n} years)',"),
    ("    semTurma: 'Marque ao menos uma turma de ingresso.',", "    semTurma: 'Tick at least one entering class.',"),
    ("    carregando: 'Carregando a turma',", "    carregando: 'Loading entering class',"),
    ("    turmasPl: 'Turmas',", "    turmasPl: 'Entering classes',"),
    ("    ressTit1: '⚠️ Ressalvas da turma de {a}',", "    ressTit1: '⚠️ Caveats for the {a} entering class',"),
    ("    ressTitN: '⚠️ Ressalvas das turmas marcadas',", "    ressTitN: '⚠️ Caveats for the ticked entering classes',"),
    ("    ressTurma: 'Turma de {a}',", "    ressTurma: '{a} entering class',"),
    ("    ressCob: '<b>Cobertura menor:</b> o MAPA-GR tem só {p} dos ingressantes desta turma; ficam de fora os cursos que nunca fizeram Enade.',", "    ressCob: '<b>Lower coverage:</b> MAPA-GR has only {p} of the entrants of this class; programmes that never took the Enade are left out.',"),
    ("    ressPerm: '<b>Acompanhamento curto:</b> só {n} anos (até {r}); {p} dos ingressantes ainda estavam matriculados, então a taxa no fim do acompanhamento ainda não é final e tende a subir.',", "    ressPerm: '<b>Short follow-up:</b> only {n} years (up to {r}); {p} of the entrants were still enrolled, so the rate at the end of follow-up is not yet final and tends to rise.',"),
    ("    ressPrazo: '<b>Fim do prazo parcial:</b> {p} dos ingressantes estão em cursos cujo prazo termina depois de {r}; eles ficam de fora dessa taxa, que passa a refletir sobretudo os cursos mais curtos.',", "    ressPrazo: '<b>Partial end of standard duration:</b> {p} of the entrants are in programmes whose standard duration ends after {r}; they are left out of that rate, which then mostly reflects the shorter programmes.',"),
    ("    ressPand: '<b>Pandemia:</b> a trajetória atravessou 2020 e 2021 (ensino remoto emergencial); compare com cuidado com as turmas anteriores.',", "    ressPand: '<b>Pandemic:</b> the trajectory went through 2020 and 2021 (emergency remote teaching); compare with earlier classes with care.',"),
    ("    entendi: 'Entendi',", "    entendi: 'Got it',"),
    ("    credFonte: 'Fonte: INEP — Indicadores de Trajetória da Educação Superior',", "    credFonte: 'Source: INEP — Higher Education Trajectory Indicators',"),
    ("    credCsv: 'Evasão por curso',", "    credCsv: 'Dropout by programme',"),
    ("    mPrazo: 'no fim do prazo do curso',", "    mPrazo: 'at the end of standard duration',"),
    ("    mAno1: 'no fim do 1º ano',", "    mAno1: 'at the end of the 1st year',"),
    ("    resumo: 'Resumo do recorte',", "    resumo: 'Summary of the selection',"),
    ("    trajetoria: 'Trajetória da turma: desistência, conclusão e quem ainda está no curso',",
     "    trajetoria: 'Class trajectory: dropout, completion and those still enrolled',"),
    ("    porGA: 'Desistência por grande área',", "    porGA: 'Dropout by broad field',"),
    ("    eixoPct: '% dos ingressantes',", "    eixoPct: '% of entrants',"),
    ("    fimAno1: 'Fim do 1º ano',", "    fimAno1: 'End of 1st year',"),
    ("    fimPrazo: 'Fim do prazo',", "    fimPrazo: 'End of standard duration',"),
    ("    ate2025: 'Fim do acompanhamento',", "    ate2025: 'End of follow-up',"),
    ("    cobertura: 'Cobertura: o MAPA-GR casa pelo código e-MEC os cursos do INEP com os que têm Enade; "
     "ficam de fora os que nunca fizeram Enade. Nas turmas marcadas entram {a} de {b} cursos-turma do INEP ({p} dos ingressantes).',",
     "    cobertura: 'Coverage: MAPA-GR matches the INEP programmes to those with an Enade by their e-MEC code; "
     "programmes that never took the Enade are left out. The ticked classes include {a} of {b} INEP programme-classes ({p} of entrants).',"),
    ("    leitura: 'Como ler: taxas sobre os ingressantes da turma, descontados os falecidos (TDA = desistentes / "
     "(ingressantes − falecidos), como no INEP). Somando cursos, somam-se as contagens, não as taxas. "
     "Quem troca de curso conta como desistente do curso de origem.',",
     "    leitura: 'How to read: rates over the entrants of the class, excluding the deceased (TDA = dropouts / "
     "(entrants − deceased), as INEP does). When programmes are added up, the counts are summed, not the rates. "
     "A student who switches programme counts as a dropout of the original programme.',"),
    ("    grupo: 'Grupo',", "    grupo: 'Group',"),
    ("    tituloRec: 'Taxas por {g}',", "    tituloRec: 'Rates by {g}',"),
    ("    top30: 'O gráfico mostra os 30 grupos com mais ingressantes; a tabela traz todos.',",
     "    top30: 'The chart shows the 30 groups with the most entrants; the table lists them all.',"),
    ("    abaixoMin: 'Grupos com menos de {m} ingressantes aparecem com —.',",
     "    abaixoMin: 'Groups with fewer than {m} entrants are shown as —.',"),
    ("    gGA: 'grande área', gAR: 'área de avaliação', gREG: 'região', gUF: 'UF',",
     "    gGA: 'broad field', gAR: 'assessment area', gREG: 'region', gUF: 'state',"),
    ("    gCT: 'categoria administrativa', gGRAU: 'grau acadêmico', gMOD: 'modalidade', gIES: 'instituição',",
     "    gCT: 'institution type', gGRAU: 'degree type', gMOD: 'delivery mode', gIES: 'institution',"),
    ("    cpcTit: 'Desistência por faixa de CPC',", "    cpcTit: 'Dropout by CPC band',"),
    ("    cpcFaixa: 'Faixa de CPC',", "    cpcFaixa: 'CPC band',"),
    ("    semCPC: 'Sem CPC',", "    semCPC: 'No CPC',"),
    ("    rho: 'Correlação de Spearman entre a desistência e o CPC contínuo, curso a curso',",
     "    rho: 'Spearman correlation between dropout and the continuous CPC, programme by programme',"),
    ("    rhoN: 'cursos com pelo menos {m} ingressantes e CPC',", "    rhoN: 'programmes with at least {m} entrants and a CPC',"),
    ("    cpcNota: 'O CPC é o do ciclo mais recente do curso que tem CPC ({a} a {b}), medido durante ou depois da "
     "trajetória da turma. Correlação não é causa: área, rede e perfil dos alunos pesam nos dois.',",
     "    cpcNota: 'The CPC is that of the most recent cycle of the programme with a CPC ({a} to {b}), measured during or "
     "after the class trajectory. Correlation is not cause: field, sector and student profile weigh on both.',"),
    ("    rhoFraca: 'fraca', rhoMod: 'moderada', rhoForte: 'forte',", "    rhoFraca: 'weak', rhoMod: 'moderate', rhoForte: 'strong',"),
    ("    cursosTit: 'Cursos do recorte',", "    cursosTit: 'Programmes in the selection',"),
    ("    cursosNota: '{n} cursos com pelo menos {m} ingressantes. Clique no cabeçalho para ordenar. "
     "A tabela mostra os {k} primeiros; o CSV traz todos.',",
     "    cursosNota: '{n} programmes with at least {m} entrants. Click a header to sort. "
     "The table shows the first {k}; the CSV has them all.',"),
    ("    colIES: 'IES', colCurso: 'Curso', colArea: 'Área', colUF: 'UF', colCat: 'Categoria',",
     "    colIES: 'Inst.', colCurso: 'Programme', colArea: 'Area', colUF: 'State', colCat: 'Type',"),
    ("    colGrau: 'Grau', colMod: 'Modalidade', colIng: 'Ingr.', colD1: 'Desist. 1º ano',",
     "    colGrau: 'Degree', colMod: 'Mode', colIng: 'Entr.', colD1: 'Dropout 1st yr',"),
    ("    colDP: 'Desist. prazo', colDF: 'Desist. final', colCF: 'Concl. final', colCPC: 'CPC',",
     "    colDP: 'Dropout std. dur.', colDF: 'Dropout final', colCF: 'Compl. final', colCPC: 'CPC',"),
    ("    nenhumGrafico: 'Nenhum gráfico nesta aba',", "    nenhumGrafico: 'No chart in this tab',"),
    ("    pngOk: 'gráficos exportados',", "    pngOk: 'charts exported',"),
    ("    csvOk: 'CSV exportado',", "    csvOk: 'CSV exported',"),
    ("    txtOk: 'Relatório exportado',", "    txtOk: 'Report exported',"),
    ("    relTit: 'MAPA-GR — Evasão por curso (INEP, Indicadores de Trajetória)',",
     "    relTit: 'MAPA-GR — Dropout by programme (INEP Trajectory Indicators)',"),
    ("    relGerado: 'Gerado em',", "    relGerado: 'Generated on',"),
    ("    relFonte: 'Fonte',", "    relFonte: 'Source',"),
    ("    relFiltros: 'Filtros',", "    relFiltros: 'Filters',"),
    ("    relGeral: 'Visão geral',", "    relGeral: 'Overview',"),
    ("    relTodas: 'todas',", "    relTodas: 'all',"),
    ("    relNenhuma: 'nenhuma',", "    relNenhuma: 'none',"),
    ("    relArea: 'Área de avaliação',", "    relArea: 'Assessment area',"),
    ("    relSigla: 'Sigla',", "    relSigla: 'Acronym',"),
    ("    relMin: 'Mínimo de ingressantes',", "    relMin: 'Minimum entrants',"),
    ("    grandeArea: 'Grande área', grau: 'Grau', modalidade: 'Modalidade', regiao: 'Região', categoria: 'Categoria',",
     "    grandeArea: 'Broad field', grau: 'Degree type', modalidade: 'Delivery mode', regiao: 'Region', categoria: 'Institution type',"),
    ("""    exatas:'Ciências Exatas e da Terra', biologicas:'Ciências Biológicas', engenharias:'Engenharias',
    saude:'Ciências da Saúde', agrarias:'Ciências Agrárias', sociais:'Ciências Sociais Aplicadas',
    humanas:'Ciências Humanas', letras:'Linguística, Letras e Artes', tecnologos:'Tecnólogos'""",
     """    exatas:'Exact and Earth Sciences', biologicas:'Biological Sciences', engenharias:'Engineering',
    saude:'Health Sciences', agrarias:'Agricultural Sciences', sociais:'Applied Social Sciences',
    humanas:'Humanities', letras:'Linguistics, Literature and Arts', tecnologos:'Technologist Programmes'"""),
    ("const GRAU_LABEL = {1:'Bacharelado', 2:'Licenciatura', 3:'Tecnológico', 0:'(sem grau)'};",
     "const GRAU_LABEL = {1:'Bachelor', 2:'Teaching degree', 3:'Technologist', 0:'(no degree type)'};"),
    ("const MOD_LABEL = {1:'Presencial', 2:'EAD', 0:'(sem modalidade)'};",
     "const MOD_LABEL = {1:'On campus', 2:'Distance learning', 0:'(no mode)'};"),
    ("const REGIAO_LABEL = { N:'Norte', NE:'Nordeste', CO:'Centro-Oeste', SE:'Sudeste', S:'Sul' };",
     "const REGIAO_LABEL = { N:'North', NE:'Northeast', CO:'Central-West', SE:'Southeast', S:'South' };"),
    # so os ROTULOS (lado direito); as chaves sao o dado do app
    ("""    'Pública Federal':'Pública Federal', 'Pública Estadual':'Pública Estadual',
    'Pública Municipal':'Pública Municipal', 'Privada com fins lucrativos':'Privada com fins lucrativos',
    'Privada sem fins lucrativos':'Privada sem fins lucrativos', 'Comunitária/Confessional':'Comunitária/Confessional',
    'Especial':'Especial'""",
     """    'Pública Federal':'Federal public', 'Pública Estadual':'State public',
    'Pública Municipal':'Municipal public', 'Privada com fins lucrativos':'Private for-profit',
    'Privada sem fins lucrativos':'Private non-profit', 'Comunitária/Confessional':'Community/denominational',
    'Especial':'Special'"""),
]
