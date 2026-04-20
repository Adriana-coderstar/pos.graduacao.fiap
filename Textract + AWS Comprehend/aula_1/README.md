# Projeto AWS Textract + Comprehend

Este projeto demonstra um pipeline simples com servicos da AWS para:

1. Gerar um PDF com dados de investimentos.
2. Enviar o PDF para um bucket S3.
3. Extrair texto do documento com Amazon Textract.
4. Analisar o texto extraido com Amazon Comprehend (sentimento, entidades e frases-chave).

## O que cada arquivo faz

- `created_pdf.py`: cria `relatorio_investimentos.pdf` e faz upload para o S3.
- `main.py`: usa o Amazon Textract para ler o PDF no S3 e salva o resultado em `texto_extraido.txt`.
- `analise.py`: usa o Amazon Comprehend para analisar o texto do arquivo `texto_extraido.txt`.
- `run_project.py`: executa o fluxo completo (PDF -> Textract -> Comprehend).
- `requirements.txt`: dependencias Python do projeto.

## Pre-requisitos

- Python 3.9+ instalado.
- Conta AWS ativa.
- AWS CLI instalado e configurado (`aws configure`).
- Bucket S3 existente (no codigo atual, o bucket usado e `curso-fiap-ia`).

## Permissoes IAM necessarias

As credenciais AWS usadas localmente precisam permitir, no minimo:

- `s3:PutObject` no bucket escolhido.
- `s3:GetObject` no bucket escolhido.
- `textract:AnalyzeDocument`.
- `comprehend:DetectSentiment`.
- `comprehend:DetectEntities`.
- `comprehend:DetectKeyPhrases`.

## Configuracao AWS

1. Configure as credenciais:

```bash
aws configure
```

2. Informe:
   - `AWS Access Key ID`
   - `AWS Secret Access Key`
   - `Default region name` (exemplo: `us-east-1`)
   - `Default output format` (opcional, ex.: `json`)

3. Se necessario, ajuste o nome do bucket no codigo:
   - `created_pdf.py`
   - `main.py`

## Instalar dependencias

No terminal, dentro da pasta do projeto:

```bash
pip install -r requirements.txt
```

## Como rodar o projeto

### Opcao recomendada (fluxo completo)

```bash
python run_project.py
```

### Opcao manual (passo a passo)

```bash
python created_pdf.py
python main.py
python analise.py
```

## Saidas geradas

- `relatorio_investimentos.pdf`: PDF criado localmente.
- Objeto no S3: `relatorio_investimentos.pdf`.
- `texto_extraido.txt`: texto extraido pelo Textract.
- Saida no terminal do `analise.py`:
  - Sentimento do texto.
  - Entidades identificadas.
  - Frases-chave encontradas.

## Observacoes importantes

- O Amazon Comprehend no script esta com `LanguageCode='pt'`, adequado para texto em portugues.
- Se houver erro de conexao/credenciais, revise:
  - Configuracao do AWS CLI.
  - Regiao configurada.
  - Permissoes IAM.
  - Nome do bucket usado no codigo.
