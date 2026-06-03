# src/grover.py
# Experimento 3: Algoritmo de Grover en 2 Qubits
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def grover_2qubits(target="11", shots=1024):
    """
    Grover para n=2 qubits buscando el estado |target>.
    1. Superposición uniforme: H en todos los qubits
    2. Oráculo de fase: marca el estado target con fase -1
    3. Difusor: amplifica la probabilidad del estado marcado
    Para n=2, 1 iteración es suficiente para alcanzar ~100%.
    """
    qc = QuantumCircuit(2, 2)

    # Paso 1: Superposición uniforme
    qc.h([0, 1])
    qc.barrier()

    # Paso 2: Oráculo de fase
    t_rev = target[::-1]
    for i, bit in enumerate(t_rev):
        if bit == "0":
            qc.x(i)
    qc.cz(0, 1)
    for i, bit in enumerate(t_rev):
        if bit == "0":
            qc.x(i)
    qc.barrier()

    # Paso 3: Difusor
    qc.h([0, 1])
    qc.x([0, 1])
    qc.cz(0, 1)
    qc.x([0, 1])
    qc.h([0, 1])
    qc.barrier()

    # Medición
    qc.measure([0, 1], [0, 1])

    print(f"\n=== Circuito Grover — target |{target}> ===")
    print(qc.draw(output="text"))

    sim = AerSimulator()
    counts = sim.run(qc, shots=shots).result().get_counts()

    print(f"\nResultados ({shots} shots):")
    for state, count in sorted(counts.items()):
        pct = count / shots * 100
        marker = " TARGET" if state == target else ""
        print(f"  |{state}>: {count}  ({pct:.1f}%){marker}")

    top = max(counts, key=counts.get)
    prob = counts[top] / shots * 100
    status = "CORRECTO" if top == target else "✗ ERROR"
    print(f"Estado más probable: |{top}> ({prob:.1f}%) — {status}")

    return counts

if __name__ == "__main__":
    targets = ["00", "01", "10", "11"]
    all_counts = {}

    for t in targets:
        counts = grover_2qubits(target=t)
        all_counts[t] = counts
        print()

    # Resumen
    print("=" * 45)
    print("RESUMEN — Grover 2 qubits")
    print("=" * 45)
    print(f"{'Target':<8} {'Prob. correcta':>15} {'OK?':>6}")
    print("-" * 45)
    for t in targets:
        counts = all_counts[t]
        top = max(counts, key=counts.get)
        prob = counts.get(t, 0) / 1024 * 100
        ok = "✓" if top == t and prob > 90 else "✗"
        print(f"|{t}>     {prob:>14.1f}%         {ok}")

    # Guardar histogramas
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    fig.suptitle("Algoritmo de Grover (n=2 qubits)")
    axes_flat = axes.flatten()
    for i, t in enumerate(targets):
        plot_histogram(all_counts[t], ax=axes_flat[i], title=f"Buscando |{t}>")
    plt.tight_layout()
    fig.savefig("capturas/grover_todos.png", dpi=150)
    plt.close(fig)
    print("\nHistogramas guardados en capturas/grover_todos.png")