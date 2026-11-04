#Frankly, a Really Elaborate and Accurate Kinematic Schematics 

import math
import numpy as np

class Těleso:
    def __init__(self,jméno,poloha=np.array([0 , 0 ,0])):
        self.jméno=jméno
        self.poloha=poloha

    def posuň(self,x):
        self.poloha=self.poloha + x

    def __repr__(self):
        return(f"{self.jméno}")

    def srovnej(self,other):
        self.poloha=other.poloha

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

class Píst(Těleso):
    def __init__(self,jméno,poloha,délka):
        super().__init__(jméno,poloha)
        self.délka=délka

class Objímka(Těleso):
    def __init__(self,jméno,poloha,délka,šířka):
        super().__init__(jméno,poloha)
        self.délka=délka
        self.šířka=šířka

class Obdélník(Těleso):
    def __init__(self,jméno,poloha,délka,šířka):
        super().__init__(jméno,poloha)
        self.délka=délka
        self.šířka=šířka

class Kruh(Těleso):
    def __init__(self,jméno,poloha,poloměr):
        super().__init__(jméno,poloha)
        self.poloměr=poloměr

class Rám:
    def __init__(self,jméno,poloha):
        self.jméno=jméno
        self.poloha=poloha

class RámRotace(Rám):
    def __init__(self,jméno,poloha):
        super().__init__(jméno,poloha)

class RámPosuv(Rám):
    def __init__(self,jméno,poloha):
        super().__init__(jméno,poloha)

class RámRovina(Rám):
    def __init__(self,jméno,poloha):
        super().__init__(jméno,poloha)

class RámObecná(Rám):
    def __init__(self,jméno,poloha):
        super().__init__(jméno,poloha)


class Vazba:
    def __init__(self,jméno,těleso1,těleso2):
        self.jméno=jméno
        self.mistr=těleso1
        self.otrok=těleso2


    def __repr__(self):
        return(f"{self.jméno} vazbí {self.mistr} a {self.otrok}")

class RotačníVazba(Vazba):
    def __init__(self,jméno,těleso1,těleso2,LokalMistr,LokalOtrok):
        super().__init__(jméno,těleso1,těleso2)
        self.LokalMistr=LokalMistr
        self.LokalOtrok=LokalOtrok
        self.RelativníPoloha=self.otrok.poloha[2] - self.mistr.poloha[2]

    def zbičuj(self,x):
        self.RelativníPoloha=self.RelativníPoloha + x
        self.otrok.poloha[2]=self.mistr.poloha[2] + self.RelativníPoloha
        e=self.otrok.poloha[0:2] +np.array([[np.cos(self.otrok.poloha[2]), np.sin(self.otrok.poloha[2])], [-np.sin(self.otrok.poloha[2]), np.cos(self.otrok.poloha[2])]]) @ self.LokalOtrok - self.mistr.poloha[0:2] - np.array([[np.cos(self.mistr.poloha[2]), np.sin(self.mistr.poloha[2])], [-np.sin(self.mistr.poloha[2]), np.cos(self.mistr.poloha[2])]]) @ self.LokalMistr
        self.otrok.poloha[0:2]-=(e)

class RotačníVazba(Vazba):
    def __init__(self,jméno,těleso1,těleso2,LokalMistr,LokalOtrok):
        super().__init__(jméno,těleso1,těleso2)
        self.LokalMistr=LokalMistr
        self.LokalOtrok=LokalOtrok
        self.RelativníPoloha=self.otrok.poloha[2] - self.mistr.poloha[2]        


class PosuvnáVazba(Vazba):
    def __init__(self,jméno,těleso1,těleso2,LokalMistr,LokalOtrok):
        super().__init__(jméno,těleso1,těleso2)
        self.LokalMistr=LokalMistr
        self.LokalOtrok=LokalOtrok

class ObecnáVazba(Vazba):
    def __init__(self,jméno,těleso1,těleso2,LokalMistr,LokalOtrok):
        super().__init__(jméno,těleso1,těleso2)
        self.LokalMistr=LokalMistr
        self.LokalOtrok=LokalOtrok

class Mechanismus:
    def __init__(self,jméno):
        self.jméno=jméno
        self.tělesa=[]
        self.vazby=[]
        self.rámy=[]
        self.topologie=[]

    def Zajeb(self,rám):
        self.rámy.append(rám)

    def Najeb(self,těleso):
        self.tělesa.append(těleso)

    def Svaž(self,vazba):
        self.vazby.append(vazba)
        self.topologie.append((vazba.mistr.jméno,vazba.otrok.jméno))

    def Mrdej(self,)