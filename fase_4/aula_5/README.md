# Mini projeto: classificação de textos em português

Demonstração de duas abordagens de **mineração de texto** sobre o mesmo conjunto de frases em português: uma **supervisionada** (rótulos conhecidos) e outra **não supervisionada** (descoberta de tópicos sem rótulos).

## O que o projeto faz

- **`supervisioned_classifier.py`**: classifica textos em três categorias fixas — **tecnologia**, **doméstico** e **comida** — usando TF-IDF e Naive Bayes multinomial. Divide os dados em treino/teste, mostra métricas de avaliação e classifica frases novas.
- **`unsupervisioned_classifier.py`**: agrupa o vocabulário em **tópicos** com **LDA (Latent Dirichlet Allocation)** via Gensim, após remover *stopwords* em português (NLTK). Não usa rótulos; os tópicos emergem dos padrões de coocorrência das palavras.

Os textos de exemplo são frases curtas sobre programação, eletrodomésticos e alimentação.

## Dependências

| Pacote | Uso |
|--------|-----|
| **scikit-learn** | Vetorização TF-IDF, Naive Bayes, métricas e divisão treino/teste (`supervisioned_classifier.py`) |
| **gensim** | Dicionário, corpus em formato *bag-of-words* e modelo LDA (`unsupervisioned_classifier.py`) |
| **nltk** | *Stopwords* em português (`unsupervisioned_classifier.py`; na primeira execução o script baixa o recurso `stopwords`) |

### Instalação das dependências

**Recomendado:** instalar tudo a partir do arquivo `requirements.txt` na raiz do projeto:

```bash
pip install -r requirements.txt
```

Isso instala **scikit-learn**, **gensim** e **nltk** nas versões mínimas indicadas no arquivo.

**Alternativa (instalação manual):**

```bash
pip install scikit-learn gensim nltk
```

> **Dica:** Em um ambiente virtual (`python -m venv .venv` e ative com `.venv\Scripts\activate` no Windows ou `source .venv/bin/activate` no Linux/macOS), rode o `pip install -r requirements.txt` dentro desse ambiente para isolar as dependências.

## Como executar o projeto

1. **Pré-requisito:** Python 3 instalado e acesso ao terminal na pasta do projeto (por exemplo, `cd` até a pasta que contém `requirements.txt` e os scripts `.py`).

2. **Instalar dependências** (uma vez), conforme a seção anterior:

   ```bash
   pip install -r requirements.txt
   ```

3. **Executar os scripts** (cada um é um programa independente; a ordem não importa):

   ```bash
   python supervisioned_classifier.py
   python unsupervisioned_classifier.py
   ```

**O que aparece na saída**

- **`supervisioned_classifier.py`:** relatório de classificação (`classification_report`) no conjunto de teste e previsões para frases novas de exemplo.
- **`unsupervisioned_classifier.py`:** tópicos descobertos pelo LDA (palavras mais associadas a cada tópico). Na primeira execução, o NLTK pode baixar e exibir mensagens sobre o pacote de dados `stopwords`.

## Casos de uso

| Cenário | Abordagem indicada | Motivo |
|---------|-------------------|--------|
| Você já tem exemplos rotulados (ex.: categorias de chamados, tipos de produto) e quer **prever a categoria** de textos novos | Supervisionada (`supervisioned_classifier.py`) | O modelo aprende mapeamento explícito texto → classe. |
| Você tem **muitos documentos sem rótulo** e quer **descobrir temas** ou apoiar análise exploratória | Não supervisionada (`unsupervisioned_classifier.py`) | LDA sugere grupos de palavras (tópicos) sem precisar de classes anotadas. |
| Explorar dados antes de rotular | Não supervisionada primeiro | Tópicos podem sugerir um esquema de categorias para rotulação manual. |
| Produção com classes estáveis e dados rotulados | Supervisionada | Métricas no conjunto de teste ajudam a medir qualidade da classificação. |

**Observação:** Os dados aqui são apenas demonstrativos; em aplicações reais é preciso mais dados, validação e possivelmente ajuste de hiperparâmetros (por exemplo, número de tópicos no LDA, pré-processamento mais rico).
