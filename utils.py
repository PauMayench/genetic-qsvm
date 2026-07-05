import pandas as pd
from sklearn.model_selection import train_test_split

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


def get_dataset(dataset_name):
    
    data_file = "datasets/hidden_manifold.csv"
    feature_cols = ["x", "y", "z"]

    df = pd.read_csv(data_file)

    #choose only the rows that we want
    X =  df[["x", "y", "z"]]
    y =  df['label']

    train_X, rest_X, train_Y, rest_y = train_test_split(X, y, train_size=100, random_state=42) # we split it two, times this is the first one
    validation_X, test_X, validation_Y, test_Y = train_test_split(rest_X, rest_y, train_size=100, test_size=40, random_state=42) # train_size is validation

    return train_X.values, train_Y.values, validation_X.values, validation_Y.values, test_X.values, test_Y.values # .values converst pandas to np arrays
    