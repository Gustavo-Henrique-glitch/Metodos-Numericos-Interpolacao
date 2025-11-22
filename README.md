<div align="center">

# 🧮 Métodos Numéricos  
## Interpolação de Lagrange e Diferenças Finitas  
### Aplicação à Taxa de Analfabetismo no Brasil (IBGE)

<img src="imagens/capa_projeto.png" width="600">

</div>

---

# 📘 Descrição Geral

Este repositório apresenta um estudo completo sobre **Interpolação Polinomial**, aplicando os métodos de **Lagrange** e **Diferenças Finitas** aos dados reais do **IBGE** relacionados à taxa de analfabetismo de pessoas acima de 15 anos no Brasil entre 1940 e 1980.

O projeto inclui:

✔ Explicação matemática dos métodos  
✔ Aplicações reais  
✔ Implementação em Python  
✔ Gráficos comparativos  
✔ Cálculo de pontos interpolados  
✔ PDF do relatório acadêmico completo  

---

# 📊 Dados Utilizados

| Ano | Taxa |
|-----|------|
| 1940 | 0.56  |
| 1950 | 0.505 |
| 1960 | 0.396 |
| 1970 | 0.336 |
| 1980 | 0.255 |

Os dados permitem construir um polinômio interpolador de **grau 4**.

---

# 🧮 Métodos Numéricos

## 🔵 1. Interpolação de Lagrange

O polinômio interpolador é:

$$
P_n(x)=\sum_{i=0}^{n} y_i L_i(x)
$$

Com:

$$
L_i(x)=\prod_{\substack{j=0\\ j\neq i}}^{n} \frac{x - x_j}{x_i - x_j}
$$

**Propriedades:**

- Não exige espaçamento constante  
- Passa exatamente por todos os pontos  
- Muito usado em gráficos, física e engenharia  

---

## 🟠 2. Interpolação por Diferenças Finitas

Usa uma **tabela de diferenças sucessivas**:

$$
\Delta y_i = y_{i+1} - y_i
$$

$$
\Delta^2 y_i = \Delta y_{i+1} - \Delta y_i
$$

Define-se:

$$
z = \frac{x - x_0}{h}
$$

O polinômio assume a forma:

$$
P(x)=y_0 + z\Delta y_0 + \frac{z(z-1)}{2!}\Delta^2 y_0 + \cdots
$$

**Propriedades:**

- Exige espaçamento constante  
- Quando os pontos são os mesmos, produz o mesmo polinômio final que Lagrange  

---

# 🌍 Aplicações na Vida Real

### ✔ Engenharia
- Análise de vibrações  
- Simulações numéricas (método dos elementos finitos)  
- Estimativa de grandezas físicas  

### ✔ Computação
- Interpolação gráfica  
- Renderização de curvas  
- Processamento digital de sinais  

### ✔ Economia e Estatística
- Previsões com poucos dados  
- Estimativas de tendências  

Neste projeto, os métodos são aplicados ao **cenário social brasileiro**, permitindo estimar o índice de analfabetismo em anos sem coleta (por ex., 1955).

---

# 🖼 Gráficos Gerados

---

## 🔵 Interpolação de Lagrange  
![Interpolação de Lagrange](imagens/lagrange.png)

## 🟠 Interpolação por Diferenças Finitas  
![Interpolação por Diferenças Finitas](imagens/diferencas_finitas.jpeg)

# 🧠 Estrutura do Código

## 📁 `CalcularPonto.py`

Arquivo principal para cálculo direto de pontos via terminal.

✔ O usuário escolhe o método  
✔ Digita um ano entre 1940 e 1980  
✔ Recebe o valor interpolado  

O cálculo usa o polinômio final simplificado:

```python
(-173 / 240000000) * x**4 +
(67849 / 12000000) * x**3 -
(7982771 / 480000) * x**2 +
(2608872437 / 120000) * x -
(2131490013 / 200)
```
## 📁 `projeto_métodos_numericos.py`

Este arquivo é responsável por:

- Centralizar os valores de x para melhorar a estabilidade numérica  
- Utilizar `numpy.polyfit` para reconstruir o polinômio interpolador  
- Gerar os dois gráficos (Lagrange e Diferenças Finitas)  
- Destacar o ponto interpolado P(1955)  
- Mostrar que ambos os métodos produzem o mesmo polinômio final  

### 🔢 Polinômio final obtido (grau 4)

O mesmo polinômio é utilizado tanto no método de Lagrange quanto no método das Diferenças Finitas:

```python
(-173 / 240000000) * x**4 + \
(67849 / 12000000) * x**3 - \
(7982771 / 480000) * x**2 + \
(2608872437 / 120000) * x - \
(2131490013 / 200)
```


