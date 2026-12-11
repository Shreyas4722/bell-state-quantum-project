# Bell State Project: Multi-Qubit Gates & Entangled States

Quantum Computing Internship, Beginner Level, Project 5
Author: Shreyas S U

## What this project does

Builds a two-qubit circuit with a Hadamard gate and a CNOT gate to create the
Bell state (|00> + |11>)/sqrt(2). When both qubits are measured, they always
give the same result: "00" or "11", never "01" or "10".

It also runs two extra experiments:

- **Anti-correlated Bell state:** an X gate on qubit 1 first, so the qubits always differ ("01" or "10").
- **Single qubit check:** measures only qubit 0 of the Bell state, showing that one qubit alone is a fair 50/50 coin.

## Files

| File | Purpose |
|---|---|
| `circuits.py` | Builds the three quantum circuits |
| `main.py` | Runs the circuits on the Aer simulator and saves results |
| `requirements.txt` | Python libraries needed |
| `outputs/` | Circuit diagrams, histograms, counts and terminal output |

## How to run

```
pip install -r requirements.txt
python main.py
```

Requires Python 3.10 or newer. Results are random, so your exact counts will
differ slightly from run to run, but "01" and "10" never appear for the Bell
state and "00" and "11" never appear for the anti-correlated state.

## Sample output

```
Bell State - measurement counts over 1024 shots:
  00: 502  (49.0%)
  11: 522  (51.0%)

Anti-Correlated Bell State - measurement counts over 1024 shots:
  01: 502  (49.0%)
  10: 522  (51.0%)

Qubit 0 Measured Alone - measurement counts over 1024 shots:
  0: 507  (49.5%)
  1: 517  (50.5%)
```
