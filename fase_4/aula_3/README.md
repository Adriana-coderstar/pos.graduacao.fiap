# Detecção de pose com MediaPipe

Este repositório contém scripts em Python que processam **vídeos** com a solução **Pose** do [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker?hl=pt-br): em cada quadro, o corpo é estimado em 2D e os **landmarks** (pontos articulares) são desenhados sobre a imagem. Um dos scripts também **conta quantas vezes** o braço é considerado “levantado” ao longo do vídeo.

## O que cada script faz

| Script | Entrada (arquivo na pasta do projeto) | Saída | Comportamento |
|--------|----------------------------------------|--------|----------------|
| `detect_pose.py` | `video.mp4` | `output_video_pose.mp4` | Detecta a pose em todos os quadros, desenha o esqueleto e grava o vídeo anotado. Abre uma janela de pré-visualização; pressione **q** para encerrar antes do fim. |
| `detect_pose_arm_up.py` | `video_arm_up.mp4` | `output_video_arm_up.mp4` | Mesma detecção e desenho, e ainda **incrementa um contador** quando pelo menos um braço passa a estar “para cima” (cotovelo acima do olho correspondente, em coordenadas normalizadas). O número aparece sobre o vídeo. Também usa **q** para sair da pré-visualização. |

## Pré-requisitos

- **Python 3** instalado (recomendado 3.8+).
- Vídeos de entrada no formato esperado pelo OpenCV (por exemplo **MP4**), com os nomes indicados na tabela acima, na **mesma pasta** dos scripts.

## Instalação das dependências

No terminal, na pasta do projeto:

```bash
pip install opencv-python mediapipe tqdm
```

(Opcional, boa prática: usar ambiente virtual `python -m venv .venv` e ativá-lo antes do `pip install`.)

## Como rodar

1. Coloque o vídeo correto ao lado dos scripts (`video.mp4` ou `video_arm_up.mp4`).
2. Execute **um** dos comandos abaixo (Windows PowerShell ou CMD; em Linux/macOS o comando é o mesmo).

**Apenas detecção de pose e gravação do vídeo anotado:**

```bash
python detect_pose.py
```

**Detecção de pose + contagem de movimentos de braço “para cima”:**

```bash
python detect_pose_arm_up.py
```

Ao final (ou ao pressionar **q**), o arquivo de saída correspondente será gerado na mesma pasta.

## Casos de uso

- **Didático / POC de visão computacional**: entender como landmarks de pose são obtidos e visualizados frame a frame.
- **Análise de movimento simples**: gerar um vídeo com o esqueleto sobreposto para revisão ou apresentação.
- **Contagem heurística de gestos**: o script `detect_pose_arm_up.py` serve como exemplo de lógica binária (braço levantado ou não) para exercícios, sinais com a mão ou contagens aproximadas de repetições — a regra (cotovelo vs. olho) pode ser ajustada no código conforme o cenário.
- **Base para extensões**: trocar entrada/saída por webcam, outros critérios de pose ou integração com outros sistemas.

## Referências

- [MediaPipe — Pose Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker?hl=pt-br)
- [ML Kit — PoseLandmark.Type](https://developers.google.com/android/reference/com/google/mlkit/vision/pose/PoseLandmark.Type)
