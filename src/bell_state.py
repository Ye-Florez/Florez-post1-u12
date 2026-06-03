# src/bell_state.py
# Experimento 1: Estado de Bell - Entrelazamiento Cuántico
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def bell_state_experiment(shots=1024):
    """
    Prepara el estado de Bell |Φ+> = (|00> + |11>) / sqrt(2) y mide.
    - Hadamard en qubit 0: crea superposición
    - CNOT (control=0, target=1): entrelaza los dos qubits
    Resultado esperado: ~50% |00> y ~50% |11>, nunca |01> ni |10>
    """
    qc = QuantumCircuit(2, 2)  # 2 qubits, 2 bits clásicos

    # Paso 1: Hadamard en qubit 0
    qc.h(0)

    # Paso 2: CNOT - genera el entrelazamiento
    qc.cx(0, 1)

    # Paso 3: medir ambos qubits
    qc.measure([0, 1], [0, 1])

    # Mostrar el circuito
    print("=== Circuito Bell |Φ+> ===")
    print(qc.draw(output="text"))

    # Simular
    simulator = AerSimulator()
    job = simulator.run(qc, shots=shots)
    counts = job.result().get_counts()

    # Mostrar resultados
    print(f"\nResultados ({shots} shots):")
    for state, count in sorted(counts.items()):
        pct = count / shots * 100
        print(f"  |{state}> : {count}  ({pct:.1f}%)")

    # Verificación
    assert "01" not in counts and "10" not in counts, \
        "ERROR: aparecieron estados no entrelazados"
    print("\n✓ Correlación perfecta verificada")

    # Guardar histograma
    fig = plot_histogram(counts, title="Estado de Bell |Φ+>")
    fig.savefig("capturas/bell_histogram.png", dpi=150)
    plt.close(fig)
    print("✓ Histograma guardado en capturas/bell_histogram.png")

    return counts

if __name__ == "__main__":
    bell_state_experiment()