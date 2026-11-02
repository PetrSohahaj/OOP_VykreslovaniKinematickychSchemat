#Frankly, a Really Elaborate and Accurate Kinematic Schematics 

import math
import numpy as np

class Těleso:
    def __init__(self,jméno,poloha=np.array([0 , 0 ,0])):
        self.jméno=jméno
        self.poloha=poloha
        self.fixace=fixace

    def posuň(self,x):
        self.poloha=self.poloha + x

    def __repr__(self):
        return(f"{self.jméno}")

    def picassovoe(self)
    


class Tyč(Těleso):
    def __init__(self,jméno,poloha,délka):
        super().__init__(jméno,poloha)
        self.délka=délka

class Válec(Těleso):
    def __init__(self,jméno,poloha,délka1,délka2,šířka):
        super().__init__(jméno,poloha)
        self.délka1=délka1
        self.délka2=délka2
        self.šířka=šířka

class Rám:
    def __init__(self,jméno,poloha,typ)