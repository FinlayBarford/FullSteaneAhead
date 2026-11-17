from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.visualization import plot_histogram
from matplotlib import pyplot as plt


print("Hello world")

qc = QuantumCircuit(21)
qc.h(0)
qc.cx(0,1)
qc.measure_all()

sampler = StatevectorSampler()
result = sampler.run([qc], shots=1024).result()
print(result[0].data.meas.get_counts())

#qc.draw("mpl")

#counts = result[0].data.meas.get_counts()
#plot_histogram(counts)

#plt.show()
