# PyEst

[![Última release](https://img.shields.io/github/v/release/PyEst/PyEst?label=última%20release&color=blue)](https://github.com/PyEst/PyEst/releases/latest)
[![Downloads Linux](https://img.shields.io/github/downloads/PyEst/PyEst/PyEst-linux.zip?label=downloads%20Linux)](https://github.com/PyEst/PyEst/releases/latest/download/PyEst-linux.zip)
[![Downloads Windows](https://img.shields.io/github/downloads/PyEst/PyEst/PyEst-windows.zip?label=downloads%20Windows)](https://github.com/PyEst/PyEst/releases/latest/download/PyEst-windows.zip)
[![CI](https://github.com/PyEst/PyEst/actions/workflows/ci.yml/badge.svg)](https://github.com/PyEst/PyEst/actions/workflows/ci.yml)

Ferramenta **desktop e offline** de análise estatística desenvolvida em Python por
[Jackson Osvaldo da Silva Braga](https://jacksonosvaldo.github.io), útil em diversas
áreas — incluindo análise de dados ambientais — para dinamizar o tratamento e a
análise de dados tabulados (CSV).

> Os links acima apontam **sempre para a release mais recente**: baixar
> `releases/latest/download/...` dispensa procurar a versão certa na página de releases.

## Visão geral do sistema

### 1. Janela principal — dados e resultados em tabelas

![PyEst: tabela de dados do CSV de exemplo e tabela de correlação](assets/captura.png)

### 2. Gráficos — barras com seleção de tipo e variável

![PyEst: gráfico de barras da variável peso, com botões Plotar e Salvar gráfico](assets/graficos.png)

### 3. Gráficos — dispersão (altura × peso)

![PyEst: gráfico de dispersão entre altura (X) e peso (Y)](assets/graficos-dispersao.png)

### 4. Regressão linear — seleção das variáveis X e Y

![PyEst: diálogo de regressão linear com Eixo X = altura e Eixo Y = peso](assets/regressao.png)

### 5. Regressão linear — resultado em tabela

![PyEst: resultado da regressão linear (inclinação, intercepto, equação e R²) em tabela](assets/regressao-resultado.png)

## Download (sempre a última versão)

| Plataforma | Arquivo | Link direto |
| --- | --- | --- |
| Linux (64 bits) | `PyEst-linux.zip` → binário único `PyEst` | [Baixar](https://github.com/PyEst/PyEst/releases/latest/download/PyEst-linux.zip) |
| Windows (64 bits) | `PyEst-windows.zip` → executável único `PyEst-windows.exe` | [Baixar](https://github.com/PyEst/PyEst/releases/latest/download/PyEst-windows.zip) |

Não é preciso instalar Python nem nenhuma biblioteca: descompacte e execute o binário.

- **Linux:** `./PyEst` (requer glibc ≥ 2.35 — builds do Ubuntu 22.04+).
- **Windows:** execute `PyEst-windows.exe`. No Wine, o ICU já vem embutido no executável.

## O que a aplicação faz

1. **Carrega um CSV** (primeira linha = nomes das colunas, sem espaços/acento nas
   variáveis) e mostra a planilha completa em uma **tabela de dados**.
2. **Calcula estatísticas** pelos menus: tendência central (média, mediana, quantil,
   moda), dispersão (amplitude, variância, desvio padrão, desvio absoluto,
   covariância, correlação) e inferência (regressão linear com seleção de X/Y).
3. Apresenta cada resultado como **tabela titulada e formatada** (variável × estatística),
   exportável em texto por **Arquivo → Salvar**.
4. **Gera gráficos** (barras, barras empilhadas, histograma, boxplot, dispersão,
   KDE e cumulativo) e permite **salvar a figura** em PNG, SVG ou PDF.

Há um CSV de exemplo em [`dev/dados_exemplo.csv`](dev/dados_exemplo.csv) (20 registros:
`idade`, `altura`, `peso`, `temperatura`) para testar tudo isso.

```mermaid
flowchart LR
    subgraph Arquitetura MVVM
        M["Model<br/>stats/model.py<br/>(funções puras, sem GUI)"]
        VM["ViewModel<br/>core/viewmodel.py<br/>(sinais Qt)"]
        V["View<br/>ui/main_window.py<br/>(janelas, tabelas, gráficos)"]
        M -->|resultado da computação| VM
        VM -->|sinais: dados, tabela de resultado, texto| V
        V -->|ações do usuário| VM
    end
    CSV["Arquivo CSV"] --> M
    V -->|salvar .txt / .png / .svg / .pdf| OUT["Saída do usuário"]
```

## Como funciona (passo a passo)

```mermaid
sequenceDiagram
    participant U as Usuária(o)
    participant V as View (janela)
    participant VM as ViewModel
    participant M as Model
    U->>V: Arquivo → Carregar Arquivo (diálogo)
    V->>VM: csv_path = arquivo escolhido
    VM->>M: load_csv()
    M-->>VM: DataFrame completo
    VM-->>V: data_changed (planilha + status bar)
    U->>V: Menu → Média (ou outro cálculo)
    V->>VM: compute_mean()
    VM->>M: função estatística
    M-->>VM: resultado (série/escalar/dict)
    VM-->>V: result_table_ready + texto formatado
    V-->>U: tabela de resultado formatada
    U->>V: Gráficos → Plotar → Salvar gráfico
    V-->>U: PNG / SVG / PDF
```

## Desenvolvimento

O projeto usa **[uv](https://docs.astral.sh/uv/)** como gerenciador único
(`pyproject.toml` + `uv.lock`; não há `requirements.txt`):

```bash
git clone https://github.com/PyEst/PyEst.git
cd PyEst
uv sync --group dev          # cria .venv com PyQt6, pandas, scipy etc.
uv run pytest -q             # testes (headless)
uv run python app.py         # roda a aplicação
```

Estrutura:

```text
source/
  app.py            entry point (QApplication + MainWindow)
  stats/model.py    Model: funções estatísticas puras e load_csv
  core/viewmodel.py ViewModel: estado (CSV/DataFrame) e sinais Qt
  ui/main_window.py View: menus, tabela de dados, tabelas de resultados, gráficos
tests/              pytest do Model e da View/ViewModel (headless)
dev/                dados de exemplo para teste manual
.github/workflows/  CI (testes) e Release (executáveis Linux/Windows)
```

Para gerar o executável localmente (um único arquivo `--onefile`):

```bash
uv run pyinstaller --onefile --name PyEst --paths source --collect-all PyQt6 source/app.py
```

## CI e releases

- **CI** (`.github/workflows/ci.yml`): roda em todo push/PR — instala com `uv` e executa `pytest`.
- **Release** (`.github/workflows/release.yml`): disparada por tag `v*` **ou manualmente**
  (Actions → Release → *Run workflow*, informando a tag — ela é criada automaticamente).
  O build gera `PyEst-linux.zip` (Ubuntu 22.04, glibc compatível) e `PyEst-windows.zip`,
  anexados à release no GitHub.

## Dúvidas ou erros

Qualquer dúvida ou problema de funcionamento: [jacksonosvaldo@live.com](mailto:jacksonosvaldo@live.com)
ou pelo [GitHub Issues](https://github.com/PyEst/PyEst/issues).

## Referência e citações

> BRAGA, Jackson Osvaldo da Silva. **PyEst**. Version 0.1. [S.l.: s.n.], 2018.

Com autor no texto: ... Braga (2018) · Com autor entre parênteses: ... (BRAGA, 2018)

### Publicações

BRAGA, J. O.; CAMPOS, L. D. [**PyEst**: Software Estatístico Desenvolvido em Python](https://github.com/PyEst/pyest.github.io/blob/master/pub/I%20JORNADA%20DE%20TECNOLOGIA%20DA%20INFORMAÇÃO%20DA%20UFRA.pdf). 2018. (Apresentação de Trabalho/Comunicação).

UNIVERSIDADE FEDERAL RURAL DA AMAZÔNIA. **PyEst - Software Estatístico Desenvolvido em Python - Jackson Osvaldo da Silva Braga**. Capanema, Pará, 10 jun. 2019. Disponível em: <https://bit.ly/2IAAIF6>.
