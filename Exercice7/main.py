
import gc
from ressource import Ressource
r = Ressource("Fichier de données")
r.utiliser()
del r
gc.collect()
