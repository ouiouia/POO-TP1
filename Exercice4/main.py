
from cercle import Cercle
c = Cercle(5.0)
print(c)
print("Aire :", c.aire())
print("Périmètre :", c.perimetre())
try:
    c.rayon = -10
except ValueError as e:
    print(f"Erreur interceptée : {e}")
print("Rayon actuel :", c.rayon)
