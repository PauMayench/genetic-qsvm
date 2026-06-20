from random import randint, randrange

class GeneticSearch():

    def _innit_(self, dataset_name, n_initial_circuits=100, mixing_circuits=100, max_models_in_memory=100000):
        
        #SEARCH parameters
        self.max_models_in_memory = max_models_in_memory
        self.n_initial_circuits = n_initial_circuits
        
        n_qubits = len(self.X_train[0])
        self.n_qubits = n_qubits
        self.n_gates = n_qubtis + 2




        #MODEL parameters
        X_train, y_train, X_val, y_val= get_dataset(dataset_name)

        self.model_context = {
            "get_gate" : [f"cx{gate}" for gate in range(n_qubits)] + ["h", "rz"], #get_gate[gate] will give the gate name.  cx1 -> control is qubit 1 
            "n_qubits": n_qubits,
            "n_gates": n_gates,
            "X_train": X_train,
            "y_train": y_train,
            "X_val": X_val,
            "y_val": y_val,
        }


        
    def get_intial_models(): 
        # n -> amount of initial circuits
        n_qubits = self.n_qubits
        n_gates = self.n_gates
        initial_models = []

        for i in range(self.n_initial_circuits):
            
            number_gates = randint(n_qubits, n_qubits*n_qubits) # random, from 1 gate per qubit to n_qubits gates per qubit
            
            target_qubits = [random.randrange(n_qubits) for _ in range(number_gates)]
            circuit_gates = [random.randrange(n_qubits) for _ in range(number_gates)]

            circuit = [(t, g) for t,g in zip(target_qubits, circuit_gates)]

            m = Model(circuit, self.model_context, iteration_created=0)
            initial_models.append(m)

        return initial_models
        
    def get_new_models(self, models, iteration):

        new_models = []
        for _ in range(self.mixing_circuits):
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

        models = get_intial_models()

        for i in range(num_iterations):

            new_models = get_new_models(models, i)

            for new_model in new_models:

                score, new_model = new_model.get_score(score_model)
                
                models.append(score, new_model)

            # sort the models and cut the list if there are too many
            models.sort(key=lambda item: item[0])
            if len(models) > self.max_models_in_memory:
                models = modles[:self.max_models_in_memory]

            



            