# Mini projeto: detecção e reconhecimento facial

Projeto da disciplina (fase 4) com dois exemplos em Python: **detecção** de rostos em tempo real com Haar Cascade (OpenCV) e **reconhecimento** de rostos conhecidos a partir de uma pasta de imagens de referência, usando a biblioteca `face_recognition` e a webcam.

## Conteúdo do repositório

| Arquivo | Função |
|--------|--------|
| `facial_detection.py` | Abre a webcam, detecta rostos com classificador Haar e desenha retângulos azuis ao redor de cada face. |
| `facial_recognition.py` | Carrega fotos de referência da pasta `images/`, compara com o vídeo da webcam e exibe nome ou “Desconhecido”. |

## Requisitos

- **Python** 3.8 ou superior (recomendado).
- **Webcam** acessível como dispositivo de vídeo (índice `0` no código).
- **Sistema**: no Windows, a instalação de `dlib` (dependência de `face_recognition`) pode exigir [Visual C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) ou o uso de wheels pré-compilados; em caso de falha, consulte a documentação do pacote `dlib`/`face_recognition` para o seu ambiente.

## Dependências

Instale com pip (recomenda-se um ambiente virtual):

```bash
python -m venv .venv
.venv\Scripts\activate
pip install opencv-python face_recognition numpy
```

- **opencv-python** (`cv2`): captura de vídeo, desenho na imagem e detecção Haar em `facial_detection.py`.
- **face_recognition**: codificação e comparação de faces em `facial_recognition.py` (depende de **dlib**).
- **numpy**: arrays e operações usadas com os frames (ex.: conversão BGR → RGB).

## Como executar

Na raiz do projeto (onde estão os `.py`):

### 1. Somente detecção de rostos (Haar Cascade)

```bash
python facial_detection.py
```

- Janela **“Face Detection”** com retângulos nos rostos.
- Pressione **`q`** para encerrar.

### 2. Reconhecimento facial (webcam + pasta `images`)

1. Crie a pasta **`images`** ao lado dos scripts.
2. Coloque fotos **`.jpg` ou `.png`** com **uma face por imagem** (preferencialmente frontal e bem iluminada).
3. Execute:

```bash
python facial_recognition.py
```

- Janela **“Video”** com retângulo vermelho e rótulo de nome (ou “Desconhecido”).
- Pressione **`q`** para sair.

**Nome exibido:** o código usa o nome do arquivo **sem extensão**, removendo o **último caractere** antes da extensão (ex.: `Maria1.jpg` → rótulo `Maria`). Ajuste os nomes dos arquivos conforme esse padrão ou altere a linha correspondente em `facial_recognition.py` se quiser outra regra.

## Casos de uso

| Caso | Script sugerido | Descrição |
|------|-----------------|-----------|
| Contar / localizar faces em vídeo ao vivo, sem identificar pessoa | `facial_detection.py` | Útil para presença de rosto, demos simples ou base para outras etapas. |
| Portaria ou lista de visitantes com fotos cadastradas | `facial_recognition.py` | Compara faces da webcam com o “cadastro” em `images/`. |
| Protótipo de controle de acesso educacional | `facial_recognition.py` | Mesma ideia, com fotos de referência por usuário (atenção a limitações de segurança em produção). |
| Aprendizado de pipeline visão computacional | Ambos | Primeiro detectar (Haar), depois reconhecer (embeddings + distância). |

## Limitações (importante)

- Reconhecimento facial em produção exige cuidados com **privacidade**, **consentimento** e **segurança**; este projeto é didático.
- Iluminação, ângulo e resolução afetam muito o resultado.
- `face_recognition` pode ser pesado em CPUs modestas; o script já reduz o frame para processamento mais rápido.

## Estrutura esperada

```
aula_1/
├── README.md
├── facial_detection.py
├── facial_recognition.py
└── images/              # criar para o reconhecimento; fotos .jpg / .png
    └── ...
```
