# 📊 Calculadora de Índice de Massa Corporal (IMC) em Python

Bem-vindo ao repositório da minha **Calculadora de IMC** desenvolvida em Python! Este projeto faz parte dos meus estudos iniciais em programação, lógica, controle de versão com Git e publicação de projetos no GitHub.

---

## 📑 Sumário
1. [Sobre o Projeto](#sobre-o-projeto)
2. [Estrutura do Projeto e Arquitetura](#estrutura-do-projeto-e-arquitetura)
3. [Passo a Passo no Terminal (Git e GitHub)](#passo-a-passo-no-terminal-git-e-github)
4. [Dicionário de Conceitos de Python Utilizados](#dicionário-de-conceitos-de-python-utilizados)
5. [Como Executar o Projeto](#como-executar-o-projeto)

---

## 🎯 1. Sobre o Projeto
O objetivo deste programa é calcular o IMC de uma pessoa com base no seu **peso (kg)** e na sua **altura (metros)**, exibindo o valor calculado com duas casas decimais e a respectiva classificação de saúde de acordo com os padrões da OMS.

Fórmula matemática aplicada:
$$\text{IMC} = \frac{\text{peso}}{\text{altura}^2}$$

---

## 🏛️ 2. Estrutura do Projeto e Arquitetura
O projeto possui uma estrutura de arquivos limpa e organizada (padrão para projetos iniciantes em Python):

```text
calculadora-imc/
│
├── main.py       # Arquivo principal contendo toda a lógica em Python
└── README.md     # Documentação detalhada do projeto (este arquivo)

## 💻 3. Passo a Passo no Terminal (Git e GitHub)

Para criar este projeto do zero, controlá-lo localmente e enviá-lo para a nuvem, executamos os seguintes comandos no terminal do VS Code:

| Passo | Comando no Terminal | O que ele faz? |
| :--- | :--- | :--- |
| **1** | `git init` | Inicializa um repositório Git vazio na pasta atual do projeto. |
| **2** | `git add .` | Adiciona todos os arquivos modificados para a área de preparação (*staging area*). |
| **3** | `git commit -m "mensagem"` | Cria um ponto de salvamento oficial (commit) com uma mensagem descritiva do que foi feito. |
| **4** | *Botão "Publicar Branch"* | Cria o repositório automaticamente na sua conta do GitHub e envia os arquivos via *push*. |

## 🧠 4. Dicionário de Conceitos de Python Utilizados

Abaixo está o resumo técnico e prático de cada instrução de código utilizada no arquivo `main.py`:

### 🔹 Funções e Estruturas Básicas
* **`def` (Definição de Função):** Permite criar blocos de código reutilizáveis e organizados. No código, usamos `def calcular_imc():` para encapsular a lógica da calculadora.
* **`print()`:** Função nativa do Python responsável por exibir textos, resultados e mensagens na tela do terminal.
* **`input()`:** Função que pausa a execução do programa, permitindo que o usuário digite dados via teclado.

### 🔹 Tipagem e Conversão de Dados
* **`float` (Número de Ponto Flutuante):** Como o comando `input()` sempre lê o que o usuário digita como um texto (`str`), usamos `float()` para converter esse texto em um número decimal (ex: `70.5` ou `1.75`), permitindo realizar operações aritméticas.

### 🔹 Operador Matemático
* **Operador `**` (Exponenciação):** Usado para calcular potências. No cálculo do IMC, escrevemos `altura ** 2`, que significa altura multiplicada por ela mesma ($\text{altura} \times \text{altura}$).

### 🔹 Estruturas Condicionais (`if`, `elif`, `else`)
Permitem que o programa tome decisões lógicas com base no valor do IMC calculado:
* **`if` (Se):** Verifica a primeira condição (ex: `imc < 18.5` para abaixo do peso).
* **`elif` (Senão se):** Testa uma nova condição caso a anterior seja falsa (ex: verificar faixas intermediárias de peso normal e sobrepeso).
* **`else` (Senão):** É o desfecho padrão caso nenhuma das condições anteriores seja verdadeira (ex: classificar como obesidade caso o valor seja 30 ou mais).