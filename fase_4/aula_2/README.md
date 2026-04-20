# Mini projeto: reconhecimento facial e expressões em vídeo

## Sobre o projeto

Este mini projeto demonstra **análise de vídeo em tempo de processamento** com foco em **faces** e **expressões emocionais**, usando Python. O fluxo lê um arquivo de vídeo (`video.mp4`), processa frame a frame com **OpenCV** e **DeepFace** (emoções) e, em um dos scripts, combina com **face_recognition** para identificar pessoas previamente cadastradas a partir de imagens na pasta `images/`.

O tema conecta-se ao **reconhecimento facial em vídeo** aplicado a **segurança** e **monitoramento**, em linha com os casos de uso descritos abaixo.

---

## Introdução ao reconhecimento facial em vídeos

O reconhecimento facial em fluxo de vídeo permite monitorar cenas, autenticar identidades e apoiar decisões de segurança com base em detecção e, quando há cadastro, identificação de rostos. Este repositório ilustra uma parcela desse ecossistema: **detecção de faces**, **estimativa de emoção dominante** e **reconhecimento de rostos conhecidos** em arquivo de vídeo gravado.

---

## Casos de uso (contexto da área)

### 1. Aplicações em vigilância

| Caso | Descrição |
|------|-----------|
| **Segurança pública** | Câmeras em espaços públicos (ruas, praças, estações) para apoiar a identificação de indivíduos de interesse e resposta a incidentes. |
| **Segurança de infraestruturas críticas** | Aeroportos, portos, usinas e órgãos governamentais: detecção e acompanhamento de possíveis ameaças. |
| **Monitoramento de eventos** | Grandes eventos (shows, esportes, manifestações): visão geral de multidões e apoio à gestão de riscos. |

### 2. Segurança e controle de acesso

| Caso | Descrição |
|------|-----------|
| **Autenticação** | Empresas autenticam colaboradores e visitantes para acesso a áreas restritas. |
| **Controle de acesso em edifícios** | Substituição ou complemento a crachás e senhas por verificação facial nas entradas. |
| **Veículos e transporte** | Verificação da identidade do condutor para reduzir uso não autorizado do veículo. |

> **Nota:** Os scripts deste repositório são um **exercício técnico** em arquivo de vídeo; o uso em vigilância ou controle de acesso real exige conformidade legal, governança de dados e políticas institucionais.

---

## Estrutura do repositório

| Arquivo / pasta | Função |
|-----------------|--------|
| `detect_expression_video.py` | Detecta faces no vídeo e desenha a **emoção dominante** por face; gera `output_video.mp4`. |
| `recognize_expression_video.py` | Igual à detecção de emoções, mas **reconhece rostos** a partir de `images/` e rotula nomes; gera `output_video_recognize.mp4`. |
| `video.mp4` | Vídeo de entrada (coloque na mesma pasta dos scripts). |
| `images/` | (Apenas no fluxo de reconhecimento) Fotos `.jpg` ou `.png` com uma face por arquivo, usadas para treinar os encodings. |

---

## Dependências

Principais bibliotecas usadas no código:

| Biblioteca | Papel |
|------------|--------|
| **opencv-python** (`cv2`) | Leitura/gravação de vídeo e desenho na imagem. |
| **deepface** | Análise de emoção (`actions=['emotion']`). |
| **face_recognition** | Codificação e comparação de rostos (script de reconhecimento). |
| **dlib** | Dependência típica do `face_recognition` (instalada junto ou via wheel). |
| **numpy** | Operações numéricas (ex.: distâncias entre encodings). |
| **tqdm** | Barra de progresso no processamento dos frames. |

O **DeepFace** pode usar **TensorFlow** (ou backend configurado) em segundo plano para os modelos de emoção.

### Instalação sugerida

1. Crie e ative um ambiente virtual (recomendado).

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

No **Windows**, se `face_recognition` / **dlib** falharem, instale [CMake](https://cmake.org/download/) e as ferramentas de compilação do Visual Studio, ou use um wheel pré-compilado de `dlib` compatível com sua versão do Python.

---

## Como executar

1. Coloque o arquivo de entrada **`video.mp4`** na mesma pasta do script.

2. **Somente emoções** (sem cadastro de pessoas):

```bash
python detect_expression_video.py
```

Saída esperada: `output_video.mp4`.

3. **Emoções + reconhecimento de rostos**:

   - Crie a pasta **`images/`** e adicione fotos (uma face por imagem), em `.jpg` ou `.png`.
   - O script deriva o nome do rótulo a partir do nome do arquivo (remove a extensão e o último caractere do nome base — por exemplo, `Maria1.jpg` → rótulo `Maria`).

```bash
python recognize_expression_video.py
```

Saída esperada: `output_video_recognize.mp4`.

---

## Resumo

| Script | Entrada principal | Saída |
|--------|-------------------|--------|
| `detect_expression_video.py` | `video.mp4` | `output_video.mp4` |
| `recognize_expression_video.py` | `video.mp4` + `images/*.jpg` ou `*.png` | `output_video_recognize.mp4` |
