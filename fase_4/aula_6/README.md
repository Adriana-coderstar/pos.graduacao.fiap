# Sumarizacao de documento `.docx` com Transformers

Este projeto le um arquivo Word (`.docx`), gera um resumo automatico usando Hugging Face Transformers e salva o resultado em um arquivo `.txt`.

## Arquivo principal

- `summarization.py`: script responsavel por ler o documento, resumir o texto e salvar a saida.

## Bibliotecas utilizadas

- `python-docx`: leitura do arquivo `.docx`
- `transformers`: pipeline de sumarizacao
- `torch`: backend utilizado pelo `transformers`

## Instalacao das dependencias

No terminal, execute:

```bash
pip install -r requirements.txt
```

## Como executar o projeto

1. (Opcional) Crie e ative um ambiente virtual no Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Motivo de usar esses comandos:

- `python -m venv .venv`: cria um ambiente virtual isolado na pasta `.venv`.
- `.\.venv\Scripts\Activate.ps1`: ativa esse ambiente no PowerShell.
- Isso evita conflito de versoes de bibliotecas com outros projetos e com o Python global da maquina.
- Tambem facilita reproduzir o projeto em outro computador usando o mesmo `requirements.txt`.

2. Instale as dependencias:

```bash
pip install -r requirements.txt
```

3. Coloque o arquivo de entrada com o nome `documento.docx` na mesma pasta do script.
4. Execute o comando:

```bash
python summarization.py
```

5. O resumo sera gerado no arquivo `resumo.txt`.

## Fluxo de execucao do script

1. Le o conteudo de `documento.docx`
2. Executa a sumarizacao com o pipeline `summarization`
3. Salva o texto resumido em `resumo.txt`

## Casos de uso

Este codigo pode ser utilizado quando voce precisa reduzir textos longos em resumos curtos de forma automatica. Exemplos:

- **Estudos e faculdade**: resumir artigos, trabalhos academicos e materiais de leitura em `.docx`.
- **Documentos corporativos**: gerar versoes resumidas de relatorios, propostas e atas de reuniao.
- **Triagem de conteudo**: obter uma visao geral rapida de varios documentos antes de leitura completa.
- **Produtividade pessoal**: transformar textos extensos em notas objetivas para revisao posterior.

## Quando usar e quando evitar

- **Use quando**: o objetivo for ganhar tempo com um resumo inicial de documentos textuais.
- **Evite quando**: for necessario alto nivel de precisao juridica, tecnica ou interpretacao humana detalhada.