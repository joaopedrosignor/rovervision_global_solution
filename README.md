# RoverVision — Gesture-Based Mars Rover Simulator

O **RoverVision** é um projeto desenvolvido em Python para a Global Solution, utilizando **Visão Computacional** para simular o controle de um rover espacial por meio de gestos capturados em tempo real pela webcam.

A solução usa **OpenCV** para captura e exibição do vídeo, **MediaPipe** para detecção da mão e reconhecimento dos gestos, e uma interface visual em OpenCV para representar um ambiente marciano 2D com rover, obstáculos, amostras e painel de telemetria.

---

## Contexto da solução

Em missões espaciais, ambientes extremos ou regiões de difícil acesso, robôs e rovers podem ser utilizados para exploração, coleta de amostras, inspeção e apoio a operações remotas.

O RoverVision propõe uma interface de controle visual baseada em gestos, permitindo que o usuário envie comandos para um rover virtual sem utilizar teclado, mouse ou hardware físico adicional.

Além do contexto espacial, a ideia também pode ser adaptada para aplicações na Terra, como:

- áreas de mineração;
- operações de resgate;
- ambientes industriais perigosos;
- inspeção remota;
- treinamento de sistemas autônomos.

---

## Objetivo

Demonstrar uma aplicação prática de **Visão Computacional com vídeo em tempo real**, dentro do contexto da economia espacial e de sistemas autônomos.

O sistema captura a imagem da webcam, detecta a mão do usuário, interpreta gestos e converte esses gestos em comandos para movimentar um rover em um ambiente simulado.

---

## Funcionalidades

- Captura de vídeo em tempo real pela webcam;
- Detecção de mão com MediaPipe;
- Reconhecimento de gestos;
- Controle de um rover virtual;
- Ambiente 2D com tema marciano;
- Obstáculos no mapa;
- Coleta de amostras;
- Popup de confirmação quando uma amostra é coletada;
- Painel de telemetria com status do rover;
- Alerta de risco de colisão;
- Interface visual desenvolvida com OpenCV;
- Código modularizado.

---

## Tecnologias utilizadas

- Python
- OpenCV
- MediaPipe
- NumPy

---

## Como funciona

O pipeline da solução segue a seguinte estrutura:

```text
Webcam
  ↓
Captura de vídeo com OpenCV
  ↓
Detecção da mão com MediaPipe
  ↓
Reconhecimento do gesto
  ↓
Conversão do gesto em comando
  ↓
Movimentação do rover virtual
  ↓
Atualização da interface visual e telemetria
```

---

## Gestos implementados

| Gesto | Comando no sistema |
|---|---|
| Polegar levantado sozinho | Mover para esquerda |
| Indicador levantado sozinho | Mover para cima |
| Médio levantado sozinho | Mover para baixo |
| Mindinho levantado sozinho | Mover para direita |
| Mão aberta | Parar |
| Indicador + médio levantados | Coletar amostra |
| Punho fechado | Parada de emergência |

> Observação: a detecção dos gestos pode variar conforme iluminação, distância da câmera, posição da mão e qualidade da webcam. Para melhor funcionamento, recomenda-se usar um fundo limpo e boa iluminação.

---

## Interface

A interface do RoverVision é exibida em uma janela única do OpenCV e contém:

- painel da câmera com a mão detectada;
- área de simulação do ambiente marciano;
- rover virtual;
- obstáculos;
- pontos de coleta de amostra;
- painel de telemetria;
- legenda dos gestos;
- popup de confirmação ao coletar uma amostra.

---

## Controles pelo teclado

| Tecla | Ação |
|---|---|
| `q` | Fechar o sistema |
| `r` | Resetar posição do rover |
| `c` | Limpar contador de amostras coletadas |

---

## Requisitos

Recomenda-se utilizar **Python 3.11** para garantir compatibilidade com o MediaPipe.

Dependências principais:

```text
opencv-python
numpy
mediapipe
```

---

## Como executar

### 1. Criar ambiente virtual

No Windows, dentro da pasta do projeto:

```bash
py -3.11 -m venv .venv
```

### 2. Ativar o ambiente virtual

```bash
.venv\Scripts\activate
```

### 3. Instalar dependências

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Caso prefira instalar manualmente:

```bash
python -m pip install opencv-python numpy mediapipe==0.10.21
```

### 4. Executar o projeto

```bash
python main.py
```

---

## Uso com webcam virtual

O projeto também pode ser utilizado com webcams virtuais, como **Iriun Webcam**.

Caso a câmera correta não abra, altere o valor de `CAMERA_INDEX` no arquivo `config.py`:

```python
CAMERA_INDEX = 0
```

Teste os valores:

```python
CAMERA_INDEX = 1
CAMERA_INDEX = 2
```

---

## Estrutura do projeto

```text
rovervision/
├── main.py
├── gesture_detector.py
├── rover_simulator.py
├── ui.py
├── config.py
├── requirements.txt
└── README.md
```

### Descrição dos arquivos

| Arquivo | Função |
|---|---|
| `main.py` | Arquivo principal que executa o sistema |
| `gesture_detector.py` | Detecta a mão e classifica os gestos |
| `rover_simulator.py` | Controla a lógica do rover, obstáculos e amostras |
| `ui.py` | Renderiza a interface visual com OpenCV |
| `config.py` | Armazena configurações gerais do projeto |
| `requirements.txt` | Lista as dependências do projeto |
| `README.md` | Documentação do projeto |

---

## Demonstração esperada

Durante a execução, o sistema deve:

1. abrir a webcam;
2. detectar a mão do usuário;
3. reconhecer os gestos;
4. movimentar o rover no mapa;
5. impedir colisões com obstáculos;
6. permitir a coleta de amostras;
7. exibir um popup de confirmação quando uma amostra for coletada.

---

## Limitações

- A detecção depende da iluminação do ambiente;
- Alguns gestos podem exigir ajuste da posição da mão;
- O projeto é uma simulação, sem controle de hardware real;
- A movimentação do rover é representada em ambiente 2D simplificado.

---

## Possíveis melhorias futuras

- Adicionar controle de velocidade;
- Adicionar novos gestos;
- Criar níveis de missão;
- Adicionar mapas diferentes;
- Registrar logs da missão;
- Usar modelos de detecção de objetos;
- Integrar com hardware físico, como Arduino ou Raspberry Pi;
- Criar uma versão web ou dashboard externo.

---

## Integrantes

 - Victor Mattenhauer Lopes Capp RM 555753

 - Artur Alves Tenca RM 555171

 - Igor Brunelli Ralo RM 555035

 - João Pedro Signor Avelar RM 558375

 - Roger Cardoso Ferreira RM 557230

