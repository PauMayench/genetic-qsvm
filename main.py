from genetic_search import GeneticSearch
from utils import save

folder_name = "exp1"

genS = GeneticSearch(
    dataset_name="hidden_manifold",
    n_initial_circuits=10,
    n_mixing_circuits=3,
)


models = genS.search(2)



save(models, folder_name, "models")


