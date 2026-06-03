# Florez-Post1-U12
## Laboratorio: Circuitos Cuánticos con Qiskit
### Arquitectura de Computadores

---
## Objetivos
1. **Implementar el Estado de Bell** — entender el entrelazamiento cuántico usando puertas Hadamard y CNOT
2. **Demostrar el algoritmo de Deutsch-Jozsa** — mostrar la primera ventaja cuántica: resolver en 1 consulta lo que clásicamente requiere 3
3. **Explorar el algoritmo de Grover** — aplicar búsqueda cuántica con aceleración cuadrática sobre un espacio de 2 qubits
4. **Interpretar histogramas** — conectar los resultados de medición con los principios cuánticos de superposición, entrelazamiento e interferencia
5. **Documentar en GitHub** — organizar el proyecto con estructura profesional, README completo y commits descriptivos


---
 
## Prerrequisitos
 
```bash
python --version        # Python 3.9+
pip install qiskit qiskit-aer matplotlib
python -c "import qiskit; print(qiskit.__version__)"
```
 
No se requiere hardware cuántico real. Todos los experimentos usan **AerSimulator**.
 
---
 
## Estructura del Repositorio
 
```
LAB12POS1/
├── README.md
├── src/
│   ├── bell_state.py
│   ├── deutsch_jozsa.py
│   └── grover.py
└── capturas/
    ├── bell_histogram.png
    ├── deutsch_jozsa_histogram.png
    ├── grover_todos.png
    ├── check1.png
    ├── check2.png
    └── check3.png
```
 
---
 
## Experimento 1 — Estado de Bell |Φ⁺⟩
 
### Circuito
 
```
     ┌───┐     ┌─┐
q_0: ┤ H ├──■──┤M├───
     └───┘┌─┴─┐└╥┘┌─┐
q_1: ─────┤ X ├─╫─┤M├
          └───┘ ║ └╥┘
c: 2/═══════════╩══╩═
                0  1
```
- **Hadamard (H)** en q₀: crea superposición `(|0⟩ + |1⟩)/√2`
- **CNOT** (control=q₀, target=q₁): entrelaza los dos qubits
### Estado resultante
 
`|Φ⁺⟩ = (|00⟩ + |11⟩) / √2`
 
### Resultados
 
| Estado | Conteo | Probabilidad |
|--------|--------|-------------|
| \|00⟩  | 507    | 49.5%       |
| \|11⟩  | 517    | 50.5%       |
| \|01⟩  | 0      | 0%          |
| \|10⟩  | 0      | 0%          |
 
**Interpretación:** El entrelazamiento garantiza correlación perfecta entre los dos qubits.
Si q₀ mide 0, q₁ también mide 0, y viceversa. Los estados |01⟩ y |10⟩ son imposibles
porque los qubits están en un estado cuántico conjunto no separable.
 
### Captura
 
![Bell Histogram](capturas/bell_histogram.png)
---
 
## Experimento 2 — Algoritmo de Deutsch-Jozsa
 
### Circuito
```
=== Circuito Deutsch-Jozsa (Constante) ===
     ┌───┐      ░  ░ ┌───┐┌─┐
q_0: ┤ H ├──────░──░─┤ H ├┤M├───
     ├───┤      ░  ░ ├───┤└╥┘┌─┐
q_1: ┤ H ├──────░──░─┤ H ├─╫─┤M├
     ├───┤┌───┐ ░  ░ └───┘ ║ └╥┘
q_2: ┤ X ├┤ H ├─░──░───────╫──╫─
     └───┘└───┘ ░  ░       ║  ║
c: 2/══════════════════════╩══╩═
                           0  1
```
```
=== Circuito Deutsch-Jozsa (Balanceada) ===
     ┌───┐      ░            ░ ┌───┐┌─┐
q_0: ┤ H ├──────░───■────────░─┤ H ├┤M├───
     ├───┤      ░   │        ░ ├───┤└╥┘┌─┐
q_1: ┤ H ├──────░───┼────■───░─┤ H ├─╫─┤M├
     ├───┤┌───┐ ░ ┌─┴─┐┌─┴─┐ ░ └───┘ ║ └╥┘
q_2: ┤ X ├┤ H ├─░─┤ X ├┤ X ├─░───────╫──╫─
     └───┘└───┘ ░ └───┘└───┘ ░       ║  ║
c: 2/════════════════════════════════╩══╩═
                                     0  1
```

### ¿Por qué 1 evaluación cuántica vs 3 clásicas?
 
**Caso clásico (peor caso para n=2):**
- Se evalúa f(00) → resultado: 0
- Se evalúa f(01) → resultado: 0
- Aún no se puede decidir: podría ser constante o balanceada
- Se necesita una tercera evaluación f(10) para estar seguros
- Total: **3 evaluaciones** (2ⁿ⁻¹ + 1 = 3)

**Caso cuántico:**
- Se aplica superposición uniforme a todos los qubits de entrada
- El oráculo evalúa **todas las entradas simultáneamente** gracias a la superposición
- La interferencia cuántica amplifica |00⟩ si es constante y lo cancela si es balanceada
- Una sola medición da la respuesta con certeza
- Total: **1 evaluación del oráculo**
### Resultados
 
| Oráculo    | Medición        | Conteo | Veredicto  |
|------------|-----------------|--------|------------|
| Constante  | `00`            | 1024   | CONSTANTE  |
| Balanceada | `11`            | 1024   | BALANCEADA |
 
**Interpretación:** El resultado es completamente determinista.
El oráculo constante siempre produce |00⟩ porque la interferencia es constructiva.
El oráculo balanceado nunca produce |00⟩ porque la interferencia es destructiva.
 
### Captura
 
![Deutsch-Jozsa Histogram](capturas/deutsch_jozsa_histogram.png)
 
---
 
## Experimento 3 — Algoritmo de Grover (n=2 qubits)

### Circuito
```
=== Circuito Grover — target |00> ===
     ┌───┐ ░ ┌───┐   ┌───┐ ░ ┌───┐┌───┐   ┌───┐┌───┐ ░ ┌─┐
q_0: ┤ H ├─░─┤ X ├─■─┤ X ├─░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░─┤M├───
     ├───┤ ░ ├───┤ │ ├───┤ ░ ├───┤├───┤ │ ├───┤├───┤ ░ └╥┘┌─┐
q_1: ┤ H ├─░─┤ X ├─■─┤ X ├─░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░──╫─┤M├
     └───┘ ░ └───┘   └───┘ ░ └───┘└───┘   └───┘└───┘ ░  ║ └╥┘
c: 2/═══════════════════════════════════════════════════╩══╩═
                                                        0  1
```
```
=== Circuito Grover — target |01> ===
     ┌───┐ ░               ░ ┌───┐┌───┐   ┌───┐┌───┐ ░ ┌─┐
q_0: ┤ H ├─░───────■───────░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░─┤M├───
     ├───┤ ░ ┌───┐ │ ┌───┐ ░ ├───┤├───┤ │ ├───┤├───┤ ░ └╥┘┌─┐
q_1: ┤ H ├─░─┤ X ├─■─┤ X ├─░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░──╫─┤M├
     └───┘ ░ └───┘   └───┘ ░ └───┘└───┘   └───┘└───┘ ░  ║ └╥┘
c: 2/═══════════════════════════════════════════════════╩══╩═
                                                        0  1
```
```
=== Circuito Grover — target |10> ===
     ┌───┐ ░ ┌───┐   ┌───┐ ░ ┌───┐┌───┐   ┌───┐┌───┐ ░ ┌─┐
q_0: ┤ H ├─░─┤ X ├─■─┤ X ├─░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░─┤M├───
     ├───┤ ░ └───┘ │ └───┘ ░ ├───┤├───┤ │ ├───┤├───┤ ░ └╥┘┌─┐
q_1: ┤ H ├─░───────■───────░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░──╫─┤M├
     └───┘ ░               ░ └───┘└───┘   └───┘└───┘ ░  ║ └╥┘
c: 2/═══════════════════════════════════════════════════╩══╩═
                                                        0  1
```
```
=== Circuito Grover — target |11> ===
     ┌───┐ ░     ░ ┌───┐┌───┐   ┌───┐┌───┐ ░ ┌─┐
q_0: ┤ H ├─░──■──░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░─┤M├───
     ├───┤ ░  │  ░ ├───┤├───┤ │ ├───┤├───┤ ░ └╥┘┌─┐
q_1: ┤ H ├─░──■──░─┤ H ├┤ X ├─■─┤ X ├┤ H ├─░──╫─┤M├
     └───┘ ░     ░ └───┘└───┘   └───┘└───┘ ░  ║ └╥┘
c: 2/═════════════════════════════════════════╩══╩═
                                              0  1
```

### ¿Por qué 1 iteración es suficiente para n=2?
 
La fórmula del número óptimo de iteraciones es:
 
`k = ⌊ (π/4) · √N ⌋`
 
Para n=2 qubits, N=4 elementos:
 
`k = ⌊ (π/4) · √4 ⌋ = ⌊ (π/4) · 2 ⌋ = ⌊ 1.57 ⌋ = 1`
 
Con 1 iteración el estado marcado recibe toda la amplitud cuántica,
alcanzando probabilidad del 100%. Usar más iteraciones reduciría la probabilidad.
 
### Resultados
 
| Target buscado | Conteo | Probabilidad obtenida | Encontrado |
|---------------|--------|-----------------------|-----------|
| \|00⟩          | 1024   | 100.0%                | ✓         |
| \|01⟩          | 1024   | 100.0%                | ✓         |
| \|10⟩          | 1024   | 100.0%                | ✓         |
| \|11⟩          | 1024   | 100.0%                | ✓         |
 
**Interpretación:** El oráculo de fase marca el estado objetivo con fase -1.
El difusor amplifica ese estado hasta concentrar toda la probabilidad en él.
Para N=4 esto ocurre exactamente en 1 iteración.
 
### Captura
 
![Grover Histogramas](capturas/grover_todos.png)
 
---
 
## Ejecución
 
```bash
python src/bell_state.py
python src/deutsch_jozsa.py
python src/grover.py
```