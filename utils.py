def get_index_gauss(center=0, std=1, n_min=0, n_max=1): #min included, max excluded
    i = round(random.gauss(center, std))
    while i >= n_max or i < n_min:
        i = round(random.gauss(center, std))
    return i


def save(variable, directory, name_to_be_saved):
    os.makedirs(directory, exist_ok=True)

    with open( directory + "/" + name_to_be_saved + ".pkl", "wb") as f:
        pickle.dump(variable, f)

def read(directory, name_saved):
    with open(directory + "/" + name_saved + ".pkl", "rb") as f:
        return pickle.load(f)

