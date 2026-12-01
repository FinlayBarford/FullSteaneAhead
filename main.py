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

    # Assumes input gate acts on one qubit
    def applyGateAllPhysical(self, gate, circ):
        for i in range(len(self.reg)):
            circ.append(gate, [circ.find_bit(self.reg[i]).index])
            #Whilst it adds them in series, transpiler makes parallel
            #Surely not the best way, asking circuit to find_bit may be slow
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

    def applyGateSubset(self, gate, indices, circ):
        for index in indices:
            circ.append(gate, [circ.find_bit(self.reg[index]).index])
        return

    #Assumes LogicalQubit is of the state |0^n\rangle
 #   def createLogicalZero(self):
#       self.applyGateSubset(IGate() - XGate(), [0,0], qc1)

#'''
qc1 = init_circuit(numberQubits,numberQRegisters)

#print(XGate()^XGate())
testQubit = LogicalQubit(qc1.qregs[0])
testQubit2 = LogicalQubit(qc1.qregs[2])

testGate = [[0,1],[1,0]]

U = UnitaryGate(testGate, label="myUnitaryGate")

testQubit.logicalH(qc1)
testQubit2.logicalZ(qc1)

testQubit.applyGateSubset(XGate(), [0,3,5], qc1)

qc1.draw("mpl")
plt.show()
'''

a = QuantumRegister(3)
b = QuantumRegister(4)

qc = QuantumCircuit(a,b)
print(qc.find_bit(b[1]).index)

qc.draw("mpl")
plt.show()
#'''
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