"""
circuits.py
Builds the quantum circuits for the Bell State project.
This file only designs circuits. It does not run them.
"""

from qiskit import QuantumCircuit


def build_bell_circuit():
    """
    Builds the Bell state (|00> + |11>)/sqrt(2).
    Expected result: the two qubits always match, giving only "00" or "11".
    """
    # 2 qubits and 2 classical bits to store the measurement results
    qc = QuantumCircuit(2, 2, name="Bell State")

    # Hadamard on qubit 0: puts it into an equal superposition of 0 and 1
    qc.h(0)

    # CNOT with qubit 0 as control and qubit 1 as target:
    # flips qubit 1 whenever qubit 0 is 1, entangling the two qubits
    qc.cx(0, 1)

    # Barrier only separates the gates from the measurements in the diagram
    qc.barrier()

    # Measure qubit 0 into classical bit 0 and qubit 1 into classical bit 1
    qc.measure([0, 1], [0, 1])
    return qc


def build_anti_bell_circuit():
    """
    Builds the anti-correlated Bell state (|01> + |10>)/sqrt(2).
    Expected result: the two qubits always differ, giving only "01" or "10".
    """
    qc = QuantumCircuit(2, 2, name="Anti-Correlated Bell State")

    # X gate on qubit 1: starts qubit 1 at 1 instead of 0
    qc.x(1)

    # Same entangling steps as the normal Bell state
    qc.h(0)
    qc.cx(0, 1)

    qc.barrier()
    qc.measure([0, 1], [0, 1])
    return qc


def build_single_qubit_check():
    """
    Control experiment: builds the Bell state but measures only qubit 0.
    Expected result: qubit 0 alone looks like a fair coin, about 50% "0" and 50% "1".
    This shows that each qubit on its own is random, and the pattern only
    appears when both qubits are measured together.
    """
    qc = QuantumCircuit(2, 1, name="Single Qubit Check")
    qc.h(0)
    qc.cx(0, 1)
    qc.barrier()

    # Measure only qubit 0
    qc.measure(0, 0)
    return qc
