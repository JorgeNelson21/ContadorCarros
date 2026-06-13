# Contador de Veículos com OpenCV

## Descrição

Projeto em Python que realiza a contagem de veículos em um vídeo de drone utilizando OpenCV e processamento de imagens.

## Tecnologias

* Python
* OpenCV
* NumPy

## Funcionamento

1. Carrega o vídeo.
2. Aplica subtração de fundo para detectar veículos em movimento.
3. Remove ruídos com operações morfológicas.
4. Utiliza uma área de detecção (sensor virtual).
5. Conta os veículos que passam pela área definida.

## Como executar

Instale as dependências:

```bash
pip install opencv-python numpy
```

Execute o programa:

```bash
python contador.py
```

## Saída

O sistema exibe:

* Vídeo original com a área de detecção.
* Máscara binária dos veículos detectados.
* Total de veículos contabilizados em tempo real.
