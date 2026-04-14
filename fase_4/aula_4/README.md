# Mini projeto: transcrição de áudio e vídeo (Speech-to-Text)

Projeto educacional que converte fala em texto usando **Python**, a biblioteca **SpeechRecognition** com o reconhecimento online do **Google** (idioma **pt-BR**) e, no fluxo de vídeo, **MoviePy** para extrair o áudio antes da transcrição.

## O que o projeto faz

| Script | Entrada | Saída |
|--------|---------|--------|
| `transcribe_audio.py` | `audio1.wav` (na mesma pasta do script) | `transcricao_audio.txt` |
| `transcribe_video.py` | `video1.mp4` | `audio1.wav` (extraído) e `transcricao1.txt` |

Ambos imprimem a transcrição no console e gravam o texto em UTF-8.

## Dependências

### Python (pip)

O arquivo `requirements.txt` lista as bibliotecas do projeto. Instale tudo de uma vez na pasta do repositório:

```bash
pip install -r requirements.txt
```

Alternativa (mesmos pacotes, sem arquivo):

```bash
pip install SpeechRecognition moviepy pydub
```

- **SpeechRecognition**: reconhecimento de fala e leitura de arquivos de áudio.
- **MoviePy**: usado apenas em `transcribe_video.py` para ler o vídeo e exportar o áudio em WAV.
- **pydub**: frequentemente necessária em conjunto com fluxos de áudio no ecossistema Python (recomendada na documentação comum do SpeechRecognition).

### Software no sistema

- **FFmpeg**: o MoviePy depende do FFmpeg para processar vídeo/áudio. Instale-o e garanta que esteja no `PATH` do sistema ([ffmpeg.org](https://ffmpeg.org/download.html)).
- **Internet**: o `recognize_google()` chama a API pública do Google Speech Recognition; é necessário estar online.

> **Nota:** o reconhecimento via Google é adequado para testes e aprendizado; para produção, avalie limites de uso, privacidade e alternativas (APIs oficiais, modelos locais, etc.).

## Como executar

Abra o terminal na pasta do projeto (onde estão os `.py` e o `requirements.txt`).

1. **(Opcional)** Crie e ative um ambiente virtual:
   - Windows (PowerShell): `python -m venv .venv` e depois `.\.venv\Scripts\Activate.ps1`
   - Linux/macOS: `python3 -m venv .venv` e depois `source .venv/bin/activate`
2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Coloque os arquivos de mídia** na mesma pasta, com os nomes que os scripts esperam:
   - Transcrição só de áudio: `audio1.wav`
   - Transcrição a partir de vídeo: `video1.mp4`
4. **Execute um dos scripts:**

   Transcrever um arquivo de áudio WAV:

   ```bash
   python transcribe_audio.py
   ```

   Extrair o áudio de um MP4 e transcrever:

   ```bash
   python transcribe_video.py
   ```

No Windows, se o comando `python` não for encontrado, tente `py transcribe_audio.py` ou `py transcribe_video.py`.

## Casos de uso

- **Legendar ou indexar conteúdo**: gerar rascunho de texto a partir de gravações ou vídeos em português do Brasil.
- **Anotações de aulas ou reuniões**: partir de um `.wav` exportado ou de um `.mp4` gravado.
- **Aprendizado de NLP / áudio**: experimentar pipeline simples “arquivo → texto” sem treinar modelo local.
- **Fluxo vídeo**: quando só existe o vídeo, o script extrai o áudio automaticamente antes de transcrever.

## Comportamento e erros comuns

- **Áudio incompreensível** (`UnknownValueError`): qualidade ruim, muito ruído ou idioma diferente do configurado.
- **Falha de rede ou serviço** (`RequestError`): problemas de conexão ou indisponibilidade do serviço do Google.
- **Vídeo sem áudio ou FFmpeg ausente**: falha na extração com MoviePy; verifique o arquivo e a instalação do FFmpeg.

## Estrutura relevante

- `requirements.txt` — dependências Python para `pip install -r requirements.txt`.
- `transcribe_audio.py` — função `transcribe_audio_to_text(audio_path, text_output_path)`.
- `transcribe_video.py` — `extract_audio_from_video(video_path, audio_path)` e a mesma lógica de transcrição do áudio.

Para outro arquivo ou caminho, ajuste as variáveis `audio_path`, `video_path` e `text_output_path` dentro de `main()` em cada script.
