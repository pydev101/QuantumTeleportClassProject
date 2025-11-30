import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer import Aer
from matplotlib import pyplot as plt
from qiskit.visualization import plot_histogram, plot_bloch_multivector, array_to_latex

def Teleport(source, entangled, dest):
    qc = QuantumCircuit(3, 3)

    # Entangled Pair
    qc.h(entangled)
    qc.cx(entangled, dest)

    qc.barrier()

    # Alice
    qc.cx(source, entangled)
    qc.h(source)

    qc.barrier()

    qc.measure([source, entangled], [source, entangled])

    qc.barrier()

    with qc.if_test((entangled, 1)):
        qc.x(2)

    with qc.if_test((source, 1)):
        qc.z(2)

    qc.barrier()

    return qc


qc = QuantumCircuit(3, 3)

qc.reset(0)
qc.reset(1)
qc.reset(2)

# Setup Qbit; Perfect would be 50/50 result unless drifting
# qc.h(0)

qc.barrier()

# Teleport
qc.compose(Teleport(0, 1, 2), inplace=True)

# Reset For up Teleport
qc.reset(0)
qc.reset(1)

qc.compose(Teleport(2, 1, 0), inplace=True)

# qc.h(0)

# Measure Result
qc.save_statevector()
qc.measure([0, 1, 2], [0, 1, 2])

# Draw the circuit
print(qc.draw(fold=400))

simulator = AerSimulator()
compiled_circuit = transpile(qc, simulator)
job = simulator.run(compiled_circuit, shots=200)
result = job.result()
# counts = result.get_counts()

out_vector = result.get_statevector()
plot_bloch_multivector(out_vector)

# Bit 3 in register = 1st bit in key str
measuredTeleportedBit = {}

print(result.get_counts())
# plt.bar(counts.keys(), counts.values())
# plt.hist(result.get_counts())
plt.show()
