import qiskit.circuit.library
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.circuit.library import UnitaryGate, XGate, SGate, HGate, ZGate
from qiskit.primitives import StatevectorSampler
from qiskit.visualization import plot_histogram
from matplotlib import pyplot as plt
import numpy as np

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

    def applyGateAllPhysical(self, gate, circ): # Assumes input gate acts on one qubit
        for i in range(len(self.reg)):
            circ.append(gate, [i]) #Whilst it adds them in series, transpiler makes parallel
        return

    def logicalH(self, circ):
        self.applyGateAllPhysical(HGate(), circ)
        return

    def logicalZ(self, circ):
        self.applyGateAllPhysical(ZGate(), circ)
        return

    def logicalX(self, circ):
        self.applyGateAllPhysical(XGate(), circ)
        return

    def logicalS(self, circ):
        self.applyGateAllPhysical(SGate().inverse(), circ) #S^dagger, fixes sign issue
        return

qc1 = init_circuit(numberQubits,numberQRegisters)


testQubit = LogicalQubit(qc1.qregs[0])

testGate = [[0,1],[1,0]]

U = UnitaryGate(testGate, label="myUnitaryGate")

testQubit.logicalH(qc1)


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