# src/deutsch_jozsa.py
# Experimento 2: Algoritmo de Deutsch-Jozsa
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def oracle_constante(n):
    """Oráculo constante f(x)=0: no hace nada."""
    return QuantumCircuit(n + 1)

def oracle_balanceada(n):
    """Oráculo balanceado: aplica CNOT del qubit i al ancilla."""
    qc = QuantumCircuit(n + 1)
    for i in range(n):
        qc.cx(i, n)
    return qc

def deutsch_jozsa(oracle_qc, n, shots=1024, nombre=""):
    """Ejecuta el algoritmo Deutsch-Jozsa con el oráculo dado."""
    qc = QuantumCircuit(n + 1, n)

    # Inicializar ancilla en |-> = H|1>
    qc.x(n)
    qc.h(range(n + 1))

    qc.barrier()

    # Aplicar oráculo
    qc.compose(oracle_qc, inplace=True)

    qc.barrier()

    # Interferencia: H en qubits de entrada
    qc.h(range(n))

    # Medir solo los qubits de entrada
    qc.measure(range(n), range(n))

    print(f"\n=== Circuito Deutsch-Jozsa ({nombre}) ===")
    print(qc.draw(output="text"))

    sim = AerSimulator()
    counts = sim.run(qc, shots=shots).result().get_counts()
    return counts

if __name__ == "__main__":
    n = 2

    # Oráculo constante
    counts_c = deutsch_jozsa(oracle_constante(n), n, nombre="Constante")
    print(f"\nResultados Constante: {counts_c}")
    print("Función detectada: CONSTANTE" if "00" in counts_c else "→ Función detectada: BALANCEADA")

    # Oráculo balanceado
    counts_b = deutsch_jozsa(oracle_balanceada(n), n, nombre="Balanceada")
    print(f"\nResultados Balanceada: {counts_b}")
    print("Función detectada: CONSTANTE" if list(counts_b.keys()) == ["00"] else "→ Función detectada: BALANCEADA")

    # Verificaciones
    assert "00" in counts_c and len(counts_c) == 1, \
        "ERROR: oráculo constante no retornó únicamente |00>"
    assert "00" not in counts_b, \
        "ERROR: oráculo balanceado retornó |00>"
    print("\nDeutsch-Jozsa verifica correctamente ambos oráculos")

    # Guardar histograma
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle("Deutsch-Jozsa: Constante vs Balanceada")
    plot_histogram(counts_c, ax=axes[0], title="Oráculo Constante")
    plot_histogram(counts_b, ax=axes[1], title="Oráculo Balanceado")
    plt.tight_layout()
    fig.savefig("capturas/deutsch_jozsa_histogram.png", dpi=150)
    plt.close(fig)
    print("Histograma guardado en capturas/deutsch_jozsa_histogram.png")