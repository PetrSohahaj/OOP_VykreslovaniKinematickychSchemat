
import numpy as np
import scipy as sp
from scipy.optimize import minimize
import copy
import ClassDef as CD
import matplotlib.pyplot as plt

  
rám1 = CD.RámRotace("Rotace",np.array([0., 0., 0.]))
rám2 = CD.RámPosuv("Posuv",np.array([5., 0., np.pi*3/4]),3.)
tyč1 = CD.Tyč("TyčRotor",np.array([0., 0., 3.14/2]),2.)
tyč2 = CD.Tyč("TyčPosuv",np.array([0., 0., -3.14/2]),4.)
objimka = CD.Objímka("Objímka",np.array([0., 0., 0.]))

rotace1 = CD.RotačníVazba("Rotace1",rám1,tyč1,np.array([0. ,0.]),np.array([0. ,0.]) )
rotace2 = CD.RotačníVazba("Rotace2",tyč1,tyč2,np.array([tyč1.délka ,0.]),np.array([0. ,0.]))
rotace3 = CD.RotačníVazba("Rotace3",tyč2,objimka,np.array([tyč2.délka ,0.]),np.array([0. ,0.]))
posuv = CD.PosuvnáVazba("Posuv",rám2,objimka,np.array([0. ,-.001]), np.array([0. ,.001]),0)

Lukasi = CD.Mechanismus("Mech1")

Lukasi.Zajeb(rám1)
Lukasi.Zajeb(rám2)

assert Lukasi.rámy[0] == rám1
assert Lukasi.rámy[1] == rám2


Lukasi.Najeb(tyč1)
Lukasi.Najeb(tyč2)
Lukasi.Najeb(objimka)

assert Lukasi.tělesa[0] == tyč1
assert Lukasi.tělesa[1] == tyč2
assert Lukasi.tělesa[2] == objimka

Lukasi.Svaž(rotace1)
Lukasi.Svaž(rotace2)
Lukasi.Svaž(rotace3)
Lukasi.Svaž(posuv)

assert Lukasi.vazby[0] == rotace1
assert Lukasi.vazby[1] == rotace2
assert Lukasi.vazby[2] == rotace3
assert Lukasi.vazby[3] == posuv


fixace=CD.FixaceRel("Posuv",2.5)
Lukasi.Fixace(fixace)



Lukasi.TopologickáAnalýza()

print(Lukasi.cile)

assert Lukasi.cile[0] == objimka.jméno
assert Lukasi.poradi_vazeb[0] == rotace1.jméno
assert Lukasi.poradi_vazeb[1] == rotace2.jméno
assert Lukasi.poradi_vazeb[2] == rotace3.jméno
assert Lukasi.poradi_vazeb[3] == posuv.jméno

Lukasi.NarovnejSe()

Lukasi.NajdiPolohu()

assert Lukasi.Chyba() < 10**(-6)

Lukasi.Kresli()