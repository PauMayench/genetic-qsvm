from utils import get_index_gauss
from qiskit import QuantumCircuit
from qiskit.circuit import ParameterVector
from qiskit_machine_learning.kernels import FidelityQuantumKernel
from sklearn.svm import SVC


class Model():
    def __init__(self, list_gates, context, iteration_created):
        
        self.list_gates = list_gates
        self.iteration_created = iteration_created 
        self.context = context
        self.saved = {}

    def random_gauss_split(self):
        get_index_gauss(center=0, std=1, n_min=0, n_max=1)


    def get_quantum_circuit(self, n_qubits, get_gate):
        
        qc = QuantumCircuit(n_qubits)

        xs = ParameterVector("theta", 2)

        for gate, qubit in self.list_gates:

            gate_name = get_gate[gate]

            if gate_name == "h":
                qc.h(qubit)

            elif gate_name == "rz":
                qc.rz(xs[qubit], qubit)
            
            elif "cx" in gate_name:
                target_q = qubit
                control_q = int(gate_name[2:])
                qc.cx(control_q, target_q)

        print(qc)
        return qc

    def define_kernel_and_svm(self, qc):

        kernel = FidelityQuantumKernel(feature_map=qc)
        svm = SVC(kernel="precomputed", probability=True)
        return kernel, svm


    def train_svm(self, kernel, svm, X_train, y_train):

        kernel_matrix_train = kernel.evaluate(x_vec=X_train)
        svm.fit(kernel_matrix_train, y_train)

        return svm

    def get_probabilities(self, kernel, svm, X_train, X_val):
        kernel_matrix_val = kernel.evaluate(x_vec=X_val, y_vec=X_train)
        y_prob = svm.predict_proba(kernel_matrix_val)
        return y_prob


    def get_predictions(self, kernel, svm, X_train, X_val):
        kernel_matrix_val = kernel.evaluate(x_vec=X_val, y_vec=X_train)
        y_pred = svm.predict(kernel_matrix_val)
        return y_pred


    def train_and_get_score(self, score_model):
    
        qc = self.get_quantum_circuit(self.context["n_qubits"], self.context["get_gate"])
        kernel, untrained_svm = self.define_kernel_and_svm(qc)

        svm = self.train_svm(kernel, untrained_svm, self.context["X_train"], self.context["y_train"])

        score = None

        if selection_model == "log_likelihood":
            probs = self.get_probabilities(kernel, svm, self.context, self.context["X_train"], self.context["X_val"])
            y_val = self.context["y_val"]

            p0 = probs[:, 0]
            p1 = probs[:, 1]
            
            p0_filtered = np.log(p0[y_val == -1])
            p1_filtered = np.log(p1[y_val == 1])

            log_likelihood = - np.sum(p0_filtered) + np.sum(p1_filtered)
            score = log_likelihood

        else:
            print(f"Score model unknown: {score_model}")
            exit()

        # save the kernel, and the trained svm
        self.saved = {
            "kernel": kernel,
            "svm": svm
        }

        return score, self # return the same object as it might be a different process and migth not have modified the model





