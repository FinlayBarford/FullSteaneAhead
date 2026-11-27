from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.visualization import plot_histogram
from matplotlib import pyplot as plt

numberQubits = 21
numberQRegisters = numberQubits//7


def init_registers(qNum, qRegNum): #Evenly distributes qubits to registers, ignoring spares
    qRegs = []
    for i in range(qRegNum):
        qRegs.append(QuantumRegister(qNum//qRegNum, 'qr'+ str(i)))
    return qRegs

def init_circuit(qNum,qRegNum):
    qRegs = init_registers(qNum, qRegNum)
    qc = QuantumCircuit(*qRegs)
    return qc
#def st_enc():

class LogicalQubit():
    def __init__(self, register):
        self.reg = register

    def transversalGate(self, gate):
        pass


qc1 = init_circuit(numberQubits,numberQRegisters)

qc1.h(qc1.qregs[0][0])
qc1.cx(qc1.qregs[0][0],qc1.qregs[1][1])


qc1.draw("mpl")
plt.show()

def firstCirc(): # Kept as a reference, remove later on
    print("Hello world")

    qc = QuantumCircuit(3)
    qc.h(0)
    qc.cx(0,1)
    qc.measure_all()

    sampler = StatevectorSampler()
    result = sampler.run([qc], shots=1024).result()
    print(result[0].data.meas.get_counts())
    qc.draw("mpl")
    return True