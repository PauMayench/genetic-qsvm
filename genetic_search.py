from random import randint, randrange
from utils import get_dataset
import random
from model import Model

class GeneticSearch():

    def __init__(self, dataset_name, n_initial_circuits=100, n_mixing_circuits=100, max_models_in_memory=100000, score_model="log_likelihood"):
        
        #SEARCH parameters
        self.max_models_in_memory = max_models_in_memory
        self.n_initial_circuits = n_initial_circuits
        self.n_mixing_circuits = n_mixing_circuits
        self.score_model = score_model
        

        #MODEL parameters
        X_train, y_train, X_val, y_val, _, _= get_dataset(dataset_name)

        n_qubits = len(X_train[0])
        self.n_qubits = n_qubits
        self.n_gates = n_qubits + 2


        self.model_context = {
            "get_gate" : [f"cx{gate}" for gate in range(n_qubits)] + ["h", "rz"], #get_gate[gate] will give the gate name.  cx1 -> control is qubit 1 
            "n_qubits": n_qubits,
            "n_gates": self.n_gates,
            "X_train": X_train,
            "y_train": y_train,
            "X_val": X_val,
            "y_val": y_val,
        }


        
    def get_intial_models(self): 
        '''
        returns a list of self.n_initial_circuits randomly generated quantum circuits
        Each cirucit has a number of gates in the range : [n_qubits, n_qubits*n_qubits]
        The possible gates are:
            CNOT
            H
            Rz
        '''
        n_qubits = self.n_qubits
        n_gates = self.n_gates
        initial_models = []

        for i in range(self.n_initial_circuits):
            
            number_gates = randint(n_qubits, n_qubits*n_qubits) # random, from 1 gate per qubit to n_qubits gates per qubit
            
            target_qubits = [random.randrange(n_qubits) for _ in range(number_gates)]
            circuit_gates = [x if x != target_qubits[i] else x+1 for i in range(number_gates)  if (x := random.randrange(n_qubits))]

            circuit = [(t, g) for t,g in zip(target_qubits, circuit_gates)]

            m = Model(circuit, self.model_context, iteration_created=0)
            initial_models.append(m)

        return initial_models
        
    def get_new_models(self, models, iteration):
        '''
        from a sorted list of models, it selects gaussianly 2 random samples with mean on the top of the list.
        whe do the following 3 times:
            A random cutting point is selected for each,
            the two new models are the left part from the first + the rigth part of the second and
                                    the left part from the second + the rigth part from the first
        This process yelds 6 new models. and we do this for n_mixing_circuits times.
        '''
        new_models = []
        for _ in range(self.n_mixing_circuits):
            i = get_index_gauss(std = 15, n_max=len(models)) 
            j = get_index_gauss(std = 15, n_max=len(models)) 

            for _ in range(3):

                left_i, rigth_i = models[i].random_gauss_split()  
                left_j, rigth_j = models[j].random_gauss_split()  
                
                circuit1 = left_i.extend(rigth_j)
                new_model1 = Model(circuit1, self.model_context, iteration)
                new_models.append(new_model1)

                circuit2 = left_j.extend(rigth_i)
                new_model2 = Model(circuit2, self.model_context, iteration)
                new_models.append(new_model2)
        return new_models
            
    def search(self, num_iterations):
        '''
        The actual search:
         we obtain initial random circuits
         each iteration:
            we generate new models 
            assign a score to each of them
        at the end we have the best circuit on the top of the models list

        '''

        models = []

        for i in range(num_iterations):

            new_models = []
            if i == 0: # first iteration
                new_models = self.get_intial_models()
            else:
                new_models = self.get_new_models(models, i)


            for new_model in new_models:

                score, new_model = new_model.train_and_get_score(self.score_model)
                
                models.append(score, new_model)

            # sort the models and cut the list if there are too many
            models.sort(key=lambda item: item[0])
            if len(models) > self.max_models_in_memory:
                models = modles[:self.max_models_in_memory]

            
        return models


            