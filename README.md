-- English Version
# Standard Atmosphere Simulator

A Python-based numerical simulation of the International Standard Atmosphere (ISA) model. This tool calculates and plots thermodynamic properties (pressure, density, temperature) and the speed of sound across different altitudes (up to 11,500 meters).

Ideal for aerospace and mechanical engineering applications, such as preliminary data generation for aerodynamic simulations and numerical modeling.

## Features

* **Physics-Based Modeling:** Uses standard gravity, thermal gradients, and gas constants to calculate atmospheric conditions.
* **Modular Architecture:** Clean separation of constants, physical formulas, data processing, and visualization.
* **Data Handling:** Utilizes `pandas` to structure the simulation results into an easy-to-use tabular format.
* **Automated Visualization:** Generates and saves plots automatically using `matplotlib`.

## Project Structure

```text
├── atmosphere.py  # Core formulas for geo-height, temperature, pressure, density, and sound speed
├── constants.py   # Physical constants (Sea level pressure/temp, Earth radius, etc.)
├── data.py        # Iterates the simulation over altitudes and returns a Pandas DataFrame
├── main.py        # Main execution script handling user input
├── plots.py       # Matplotlib functions to generate and save graphs
└── results/       # Output directory for the generated .png graphs
```

## Prerequisites

Make sure you have Python installed along with the following libraries:

```bash
pip install pandas matplotlib
```

## How to Run

1. Clone this repository to your local machine.
2. Ensure there is a folder named `results/` in the root directory.
3. Run the main script:

```bash
python main.py
```

4. When prompted, enter the altitude step increment (a value between 1 and 2000 meters).
5. The script will calculate the properties and open/save the following graphs in the `results/` folder:
   * `temperature.png`
   * `pressure.png`
   * `density.png`
   * `sound_speed.png`

## Applications
This project bridges the gap between raw mathematical formulas and programmatic data analysis, serving as a robust foundation for more complex flight dynamics or aerodynamic scripting.

-- Versão em Português

# Simulador de Atmosfera Padrão

Uma simulação numérica em Python do modelo de Atmosfera Padrão Internacional (ISA). Esta ferramenta calcula e plota propriedades termodinâmicas (pressão, densidade, temperatura) e a velocidade do som em diferentes altitudes (até 11.500 metros).

Ideal para aplicações em Engenharia Mecânica e Aeroespacial, como a geração de dados preliminares para simulações numéricas, testes aerodinâmicos de asas e estudos de dinâmica de voo.

## Funcionalidades

* **Modelagem Baseada em Física:** Utiliza gravidade padrão, gradientes térmicos e constantes dos gases para calcular as condições atmosféricas.
* **Arquitetura Modular:** Separação clara entre constantes, fórmulas físicas, processamento de dados e visualização.
* **Manipulação de Dados:** Utiliza a biblioteca `pandas` para estruturar os resultados da simulação em um formato tabular prático.
* **Visualização Automatizada:** Gera e salva gráficos automaticamente utilizando `matplotlib`.

## Estrutura do Projeto

```text
├── atmosphere.py  # Fórmulas principais para altitude geopotencial, temperatura, pressão, densidade e vel. do som
├── constants.py   # Constantes físicas (Pressão/Temp ao nível do mar, Raio da Terra, etc.)
├── data.py        # Itera a simulação pelas altitudes e retorna um DataFrame do Pandas
├── main.py        # Script principal de execução que gerencia a entrada do usuário
├── plots.py       # Funções do Matplotlib para gerar e salvar os gráficos
└── results/       # Diretório de saída para os gráficos .png gerados
```

## Pré-requisitos

Certifique-se de ter o Python instalado junto com as seguintes bibliotecas:

```bash
pip install pandas matplotlib
```

## Como Executar

1. Clone este repositório para a sua máquina local.
2. Certifique-se de que existe uma pasta chamada `results/` no diretório raiz.
3. Execute o script principal:

```bash
python main.py
```

4. Quando solicitado, insira o incremento de altitude (um valor entre 1 e 2000 metros).
5. O script calculará as propriedades e abrirá/salvará os seguintes gráficos na pasta `results/`:
   * `temperature.png`
   * `pressure.png`
   * `density.png`
   * `sound_speed.png`

## Aplicações
Este projeto conecta fórmulas matemáticas à análise de dados programática. Ele serve como uma base sólida para a construção de scripts mais complexos voltados para simulações de engenharia.