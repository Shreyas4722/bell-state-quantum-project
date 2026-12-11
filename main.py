"""
main.py
Runs the Bell State circuits on the Qiskit Aer simulator,
prints the measurement counts, and saves the circuit diagrams
and histograms into the outputs folder.

Run with:  python main.py
"""

import os
import json

import matplotlib
matplotlib.use("Agg")  # save images to files without opening a window
import matplotlib.pyplot as plt

from qiskit import transpile
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator

from circuits import (
    build_bell_circuit,
    build_anti_bell_circuit,
    build_single_qubit_check,
)

SHOTS = 1024          # how many times each circuit is run
OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)
simulator = AerSimulator()


def show_statevector(qc, label):
    """
    Prints the ideal quantum state before measurement.
    Measurements are removed because a statevector describes the state
    while it is still in superposition.
    """
    state = Statevector(qc.remove_final_measurements(inplace=False))
    print(f"\n{label} - state before measurement:")
    for bitstring, amplitude in state.to_dict().items():
        probability = abs(amplitude) ** 2
        print(f"  |{bitstring}>  amplitude = {amplitude.real:+.4f}   probability = {probability:.2f}")


def run_and_save(qc, name, title):
    """Draws the circuit, runs it on the simulator, and saves the results."""

    # 1. Save the circuit diagram as an image
    fig = qc.draw("mpl", style="iqp")
    fig.savefig(f"{OUTPUT_DIR}/{name}_circuit.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    # 2. Convert the circuit into gates the simulator understands, then run it
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=SHOTS).result()

    # 3. Read how many times each outcome appeared
    counts = dict(sorted(result.get_counts().items()))

    print(f"\n{title} - measurement counts over {SHOTS} shots:")
    for outcome, count in counts.items():
        print(f"  {outcome}: {count}  ({100 * count / SHOTS:.1f}%)")

    # 4. Save the histogram as an image
    fig = plot_histogram(counts, title=title, figsize=(6, 4))
    fig.savefig(f"{OUTPUT_DIR}/{name}_histogram.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    return counts


if __name__ == "__main__":
    print("=" * 55)
    print(" Bell State Project: Multi-Qubit Gates & Entanglement")
    print("=" * 55)

    bell = build_bell_circuit()
    anti_bell = build_anti_bell_circuit()
    single = build_single_qubit_check()

    # Show the ideal quantum states
    show_statevector(bell, "Bell State")
    show_statevector(anti_bell, "Anti-Correlated Bell State")

    # Run all three experiments
    all_counts = {
        "bell": run_and_save(bell, "bell", "Bell State"),
        "anti_bell": run_and_save(anti_bell, "anti_bell", "Anti-Correlated Bell State"),
        "single_qubit": run_and_save(single, "single_qubit", "Qubit 0 Measured Alone"),
    }

    # Save all counts to a file for the report
    with open(f"{OUTPUT_DIR}/results.json", "w") as f:
        json.dump(all_counts, f, indent=2)

    print(f"\nAll images and results saved in the '{OUTPUT_DIR}' folder.")
