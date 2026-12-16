# MAPA-GR

**Monitoramento e Análise da Formação Acadêmica na Graduação**

Sistema interativo e gratuito para explorar a qualidade da graduação brasileira pelos
indicadores do **INEP/SINAES** — CPC, ENADE, IDD e IGC — em **34.844 cursos** (61.453 avaliações) de todas as
9 grandes áreas do conhecimento.

### 🔗 Abrir o aplicativo: **https://david888azv.github.io/Mapa-GR/**

| | |
|---|---|
| 📊 **Painel principal** | https://david888azv.github.io/Mapa-GR/ |
| 📈 **Estatísticas** | https://david888azv.github.io/Mapa-GR/estatisticas.html |
| ⚖️ **Comparador de cursos** | https://david888azv.github.io/Mapa-GR/comparador.html |
| 🎓 **Censo da Educação Superior** | https://david888azv.github.io/Mapa-GR/censo.html |
| 🚪 **Evasão por curso** | https://david888azv.github.io/Mapa-GR/evasao.html |
| 📖 **Documentação e fontes** | https://david888azv.github.io/Mapa-GR/help-doc.html |

Parte do projeto de divulgação científica **DA ciência** — https://daciencia.org

## Escopo

- **Cobertura**: 34.844 cursos de graduação (61.453 avaliações, uma por curso e ciclo), em 9 grandes áreas (Exatas, Biológicas,
  Engenharias, Agrárias, Saúde, Sociais Aplicadas, Humanas, Letras e Tecnólogos)
- **Ciclos ENADE**: 2017, 2018, 2021, 2022, 2023, 2025 e 2026 (conforme a área); o ciclo 2019 ainda não está na base. Os de
  2025 e 2026 ainda não têm CPC nem IDD. Bacharelados e tecnólogos de 2025 trazem nota contínua;
  licenciaturas (2025) e Medicina (2025 e Enamed 2026) seguem o modelo novo do INEP: só o Conceito Enade, calculado pelo
  percentual de concluintes acima do padrão de proficiência, sem CPC nem IDD
- **Censo da Educação Superior**: matrículas, ingressantes e concluintes, 2017–2024
- **Evasão por curso** (v2.12; 12 turmas desde a v2.13): taxas de desistência, conclusão e
  permanência das turmas de ingresso de 2010 a 2021, cada uma acompanhada por até 10 anos (até
  2019–2025, conforme a turma) pelos *Indicadores de Trajetória da Educação Superior* do INEP, em
  33.752 cursos (83–92 % dos ingressantes, conforme a turma); turmas marcadas são somadas e cada
  uma vem de `docs/dados/evasao_<turma>.json`. Três momentos (1º ano, prazo do curso, fim do acompanhamento),
  recortes por área, UF, rede e IES, evasão × CPC e lista de cursos. Gerado por
  `build/gerar_evasao.py`. No recorte por curso, quem troca de curso conta como desistente
- **Indicadores**: CPC, ENADE, IDD, IGC, % Doutores, Infraestrutura, Organização
  Didático-Pedagógica, Regime de Trabalho
- **Instituição de referência** (v2.10): ao abrir, escolhe-se uma entre as **2.593
  instituições** da base — 260 públicas, 2.190 privadas, 109 comunitárias ou confessionais e
  34 especiais —, que passa a ser destacada (★) na comparação. Busca por sigla, nome, UF ou
  categoria; link direto por sigla (`?ies=UFMG`, `?ies=UNIEURO`) ou pelo código da IES do
  INEP (`?ies=1113`), obrigatório nas 176 siglas usadas por mais de uma instituição. O
  seletor define só o destaque: os cursos de **todas** as instituições sempre entram na
  análise. Até a v2.9 só as públicas eram selecionáveis.
- **Códigos e-MEC** (v2.6): cada linha do ranking traz os códigos e-MEC da **IES** e do
  **curso** (`2 / 1188880`); no CSV saem separados em `cod_ies_emec` e `cod_curso_emec`.
  São os códigos vigentes na inscrição do ENADE daquele ciclo, não os do cadastro atual
- **Sugestões** (v2.8): botão **"💡 Sugerir melhoria"** na barra lateral das quatro telas,
  que abre o formulário em `daciencia.org/sugestao` — sigla da IES obrigatória, nome e
  e-mail opcionais, texto de até 250 palavras. No painel principal a sigla da instituição
  de referência já vai preenchida. O formulário fica **fora** do aplicativo, em outro
  domínio
- **Funciona offline** (PWA) e não coleta dados de quem usa — o botão de sugestões não muda
  isso: só sai daqui o que a pessoa escrever, de propósito, no formulário

> A **USP só aparece a partir do ciclo 2025**: até 2023 não participava do ENADE e não tem uma única
> linha nos Indicadores de Qualidade do INEP — ausência da fonte. Em 2025 ela entra,
> com 47 cursos, e no Enamed 2026, com os 3 de Medicina.

## Distinção MAPA-PG × MAPA-GR

| | MAPA-PG | MAPA-GR |
|---|---|---|
| Nível | Pós-graduação | Graduação |
| Órgão | CAPES | INEP/SINAES |
| Escala | 1–7 | 1–5 |
| Unidade | Programa | Curso |

**Projeto irmão (pós-graduação): MAPA-PG**
- Aplicativo: https://david888azv.github.io/Mapa-PG-UnB/
- Repositório: https://github.com/david888azv/Mapa-PG-UnB

## Como instalar no celular (Android)

1. Abra https://david888azv.github.io/Mapa-GR/ no Chrome
2. Menu `⋮` → *Adicionar à tela inicial*
3. O app aparece com ícone próprio, funciona offline após a primeira abertura e atualiza automaticamente

## Estrutura do repositório

```
mapa-gr/
├── 1.0-mapa-gr.html         # versão standalone
├── dados_inep.json          # dataset consolidado (gerado por gerar_mapa_gr.py)
├── help-doc.html            # documentação
├── gerar_mapa_gr.py         # script de extração dos XLSX do INEP
├── build/
│   └── gerar_ies.py         # índice das 2.593 IES, públicas e privadas (seletor de referência)
├── docs/                    # PWA servida pelo GitHub Pages
│   ├── index.html
│   ├── manifest.json
│   ├── sw.js
│   ├── chart.umd.min.js
│   ├── dados_inep.json
│   ├── help-doc.html
│   ├── dados/               # área-*.json + ies.json
│   └── icons/
├── offline/                 # distribuição local, 5 páginas autocontidas
│   └── gerar_offline.py     # regera a versão offline a partir de docs/
└── logos/
```

A pasta `dados_inep/` local (arquivos XLSX brutos do INEP, ~15 MB) não é commitada — ver `.gitignore`. Para regenerar o dataset, baixe os arquivos dos Indicadores de Qualidade do portal INEP e rode `python3 gerar_mapa_gr.py`.

Para reconstruir o índice do seletor de referência: `python3 build/gerar_ies.py`
(lê os `docs/dados/*.json` de curso e grava `docs/dados/ies.json`). Depois de
alterar `docs/`, regere a versão local com `cd offline && python3 gerar_offline.py`.

## Fontes de dados

Todos os dados provêm do **Portal de Dados Abertos do INEP** (https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos), publicados sob a Lei de Acesso à Informação (Lei n. 12.527/2011).

URLs específicas documentadas em `help-doc.html`.

## Autor

**Prof. Titular David Lima Azevedo**
Grupo de Dinâmica e Ab Initio (GDAI) · Núcleo de Estrutura da Matéria
Instituto de Física — Universidade de Brasília (UnB)

- ORCID: https://orcid.org/0000-0002-3456-554X
- Google Scholar: https://scholar.google.com.br/citations?hl=en&user=o-qWsUAAAAAJ&view_op=list_works&sortby=pubdate
- Lattes: http://lattes.cnpq.br/3892893860696339
- E-mail: david888azv@unb.br

## Como citar

AZEVEDO, D. L. **MAPA-GR — um sistema interativo para monitoramento e análise da
graduação brasileira: aplicação a dados do Censo e do ENADE com estudo de caso da
UnB, das Ciências Exatas e da Física**. *Physicae Organum*, Brasília, v. 11, n. 1,
2026. DOI: [10.26512/2446-564X2026e62165](https://periodicos.unb.br/index.php/physicae/article/view/62165/45055).

Veja também `CITATION.cff` (formato legível por máquina).
