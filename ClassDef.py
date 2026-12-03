import numpy as np
import scipy as sp
from scipy.optimize import minimize
import copy
import matplotlib.pyplot as plt
class Těleso:
    def __init__(self,jméno,poloha=np.array([0 , 0 ,0])):
        self.jméno=jméno
        self.poloha=poloha
        self.parentclass="Těleso"

    def posuň(self,x):
        self.poloha=self.poloha + x

    def __repr__(self):
        return(f"{self.jméno}")

    def srovnej(self,other):
        self.poloha=other.poloha
class Tyč(Těleso):
    def __init__(self,jméno,poloha,délka):
        super().__init__(jméno,poloha)
        self.délka=délka

    def kresli(self, ax=None):
        if ax is None:
            ax = plt.gca()
        xx = [self.poloha[0], self.poloha[0]+self.délka*np.cos(self.poloha[2])]
        yy = [self.poloha[1], self.poloha[1]+self.délka*np.sin(self.poloha[2])]
        ax.plot(xx,yy,color="black",zorder = 4)
class Válec(Těleso):
    def __init__(self,jméno,poloha,délka1 = 0.5,délka2 = 1,šířka = 0.2):
        super().__init__(jméno,poloha)
        self.délka1=délka1
        self.délka2=délka2
        self.šířka=šířka

    def kresli(self, ax=None):
        if ax is None:
            ax = plt.gca()
        trfmatrix = np.array([[np.cos(self.poloha[2]), -np.sin(self.poloha[2])], [np.sin(self.poloha[2]), np.cos(self.poloha[2])]])
        cara1 = np.array([[0, self.délka1],[0,0]])
        cara2 = np.array([[self.délka1,self.délka1],[-self.šířka/2,self.šířka/2]])
        cara3 = np.array([[self.délka1,self.délka1+self.délka2],[self.šířka/2,self.šířka/2]])
        cara4 = np.array([[self.délka1,self.délka1+self.délka2],[-self.šířka/2,-self.šířka/2]])
        
        cara1 = (trfmatrix @ cara1).T + self.poloha[0:2]
        cara2 = (trfmatrix @ cara2).T + self.poloha[0:2]
        cara3 = (trfmatrix @ cara3).T + self.poloha[0:2]
        cara4 = (trfmatrix @ cara4).T + self.poloha[0:2]

        ax.plot(cara1[:,0],cara1[:,1],color="black",zorder = 4)
        ax.plot(cara2[:,0],cara2[:,1],color="black",zorder = 4)
        ax.plot(cara3[:,0],cara3[:,1],color="black",zorder = 4)
        ax.plot(cara4[:,0],cara4[:,1],color="black",zorder = 4)
        

class Píst(Těleso):
    def __init__(self,jméno,poloha,délka):
        super().__init__(jméno,poloha)
        self.délka=délka

class Objímka(Těleso):
    def __init__(self,jméno,poloha,délka=0.5,šířka=0.2):
        super().__init__(jméno,poloha)
        self.délka=délka
        self.šířka=šířka

    def kresli(self, ax=None):
        if ax is None:
            ax = plt.gca()
        trfmatrix = np.array([[np.cos(self.poloha[2]), -np.sin(self.poloha[2])], [np.sin(self.poloha[2]), np.cos(self.poloha[2])]])
        xx = np.array([-self.délka/2, self.délka/2, self.délka/2, -self.délka/2])
        yy = np.array([-self.šířka/2, -self.šířka/2, self.šířka/2, self.šířka/2])
        xxyy = np.array([xx,yy])
        xxyy1 = (trfmatrix @ xxyy).T + self.poloha[0:2]
        xx = xxyy1[:,0]
        yy = xxyy1[:,1]

        ax.fill(xx,yy,facecolor = "white", edgecolor = "black",linewidth=1.5,zorder=3)
        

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
        self.parentclass="Rám"

    def kresli(self, ax=None):
        pass

class RámRotace(Rám):
    def __init__(self,jméno,poloha):
        super().__init__(jméno,poloha)

    def kresli(self, ax=None):
        if ax is None:
            ax = plt.gca()
        a=0.3
        xxyy=np.array([[0, a*np.cos(-np.pi/3), a*np.cos(-2*np.pi/3),0],[0, a*np.sin(-np.pi/3), a*np.sin(-2*np.pi/3),0]])
        trfmatrix = np.array([[np.cos(self.poloha[2]), -np.sin(self.poloha[2])], [np.sin(self.poloha[2]), np.cos(self.poloha[2])]])
        xxyy1 = trfmatrix @ xxyy
        xxyy1 = xxyy1.T + self.poloha[0:2]
        ax.plot(xxyy1[:,0],xxyy1[:,1],color="black")
        carka1 =np.array([[a*np.cos(-np.pi/3)+a/4*np.cos(-np.pi),a*np.cos(-np.pi/3)+a/4*np.cos(-np.pi)+a/3*np.cos(5/4*np.pi)],[a*np.sin(-np.pi/3)+a/3*np.sin(-np.pi),a*np.sin(-np.pi/3)+a/3*np.sin(-np.pi)+a/3*np.sin(5/4*np.pi)]])
        carka2 = carka1 + np.array([[-a/4,-a/4],[0,0]])
        carka3 = carka2 + np.array([[-a/4,-a/4],[0,0]])

        carka1 = (trfmatrix @ carka1).T + self.poloha[0:2]
        carka2 = (trfmatrix @ carka2).T + self.poloha[0:2]
        carka3 = (trfmatrix @ carka3).T + self.poloha[0:2]
        ax.plot(carka1[:,0],carka1[:,1],color="black")
        ax.plot(carka2[:,0],carka2[:,1],color="black")
        ax.plot(carka3[:,0],carka3[:,1],color="black")

class RámPosuv(Rám):
    def __init__(self,jméno,poloha,délka = 1,šířka = 0.3):
        super().__init__(jméno,poloha)
        self.délka = délka
        self.šířka = šířka

    def kresli(self, ax=None):
        if ax is None:
            ax = plt.gca()
        trfmatrix = np.array([[np.cos(self.poloha[2]), -np.sin(self.poloha[2])], [np.sin(self.poloha[2]), np.cos(self.poloha[2])]])
        cara1 = np.array([[0, self.délka],[0, 0]])
        cara2 = np.array([[0,0],[-self.šířka/2,self.šířka/2]])
        carka1 = np.array([[0, self.šířka/3*np.cos(3/4*np.pi)],[self.šířka/4,self.šířka/4+self.šířka/3*np.sin(3/4*np.pi)]])
        carka2 = carka1 + np.array([[0,0],[-self.šířka/4,-self.šířka/4]])
        carka3 = carka2+ np.array([[0,0],[-self.šířka/4,-self.šířka/4]])

        cara1 = (trfmatrix @ cara1).T + self.poloha[0:2]
        cara2 = (trfmatrix @ cara2).T + self.poloha[0:2]
        carka1 = (trfmatrix @ carka1).T + self.poloha[0:2]
        carka2 = (trfmatrix @ carka2).T + self.poloha[0:2]
        carka3 = (trfmatrix @ carka3).T + self.poloha[0:2]
        ax.plot(cara1[:,0],cara1[:,1],color="black")
        ax.plot(cara2[:,0],cara2[:,1],color="black")
        ax.plot(carka1[:,0],carka1[:,1],color="black") 
        ax.plot(carka2[:,0],carka2[:,1],color="black")
        ax.plot(carka3[:,0],carka3[:,1],color="black")


class RámRovina(Rám):
    def __init__(self,jméno,poloha):
        super().__init__(jméno,poloha)

class RámObecná(Rám):
    def __init__(self,jméno,poloha):
        super().__init__(jméno,poloha)

class Vazba:
    def __init__(self,jméno,těleso1,těleso2):
        self.jméno=jméno
        self.mistr=copy.deepcopy(těleso1)
        self.otrok=copy.deepcopy(těleso2)


    def __repr__(self):
        return(f"{self.jméno} vazbí {self.mistr} a {self.otrok}")

    def kresli(self, ax=None):
        pass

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

    def zmlať(self,x):
        self.RelativníPoloha= x
        self.otrok.poloha[2]=self.mistr.poloha[2] + self.RelativníPoloha
        e=self.otrok.poloha[0:2] +np.array([[np.cos(self.otrok.poloha[2]), -np.sin(self.otrok.poloha[2])], [np.sin(self.otrok.poloha[2]), np.cos(self.otrok.poloha[2])]]) @ self.LokalOtrok - self.mistr.poloha[0:2] - np.array([[np.cos(self.mistr.poloha[2]), -np.sin(self.mistr.poloha[2])], [np.sin(self.mistr.poloha[2]), np.cos(self.mistr.poloha[2])]]) @ self.LokalMistr
        self.otrok.poloha[0:2]-=(e)

    def kresli(self, ax=None):
        if ax is None:
            ax = plt.gca()
        r = .05
        xy = self.mistr.poloha[0:2] + np.array([[np.cos(self.mistr.poloha[2]), -np.sin(self.mistr.poloha[2])], [np.sin(self.mistr.poloha[2]), np.cos(self.mistr.poloha[2])]]) @ self.LokalMistr
        xxyy = (xy[0],xy[1])
        kruh = plt.Circle(xxyy,r,facecolor = "white", edgecolor = "black",linewidth=1.5,zorder=10)
        ax.add_patch(kruh)

class PosuvnáVazba(Vazba):
    def __init__(self,jméno,těleso1,těleso2,LokalMistr,LokalOtrok,deltafi=None):
        super().__init__(jméno,těleso1,těleso2)
        self.LokalMistr=LokalMistr
        self.LokalOtrok=LokalOtrok
        if deltafi is None:
            self.deltafi=self.mistr.poloha[2]-self.otrok.poloha[2]
        else:
            self.deltafi=deltafi
        matice_rotace_mistr = np.array([[np.cos(self.mistr.poloha[2]), np.sin(self.mistr.poloha[2])], [-np.sin(self.mistr.poloha[2]), np.cos(self.mistr.poloha[2])]])
        matice_rotace_otrok = np.array([[np.cos(self.otrok.poloha[2]), np.sin(self.otrok.poloha[2])], [-np.sin(self.otrok.poloha[2]), np.cos(self.otrok.poloha[2])]])
        self.RelativníPoloha=np.linalg.norm((self.mistr.poloha[0:2]+np.dot(matice_rotace_mistr, self.LokalMistr)-self.otrok.poloha[0:2]-np.dot(matice_rotace_otrok, self.LokalOtrok)))

    def zbičuj(self,x):
        self.RelativníPoloha=self.RelativníPoloha + x
        matice_rotace_mistr = np.array([[np.cos(self.mistr.poloha[2]), np.sin(self.mistr.poloha[2])], [-np.sin(self.mistr.poloha[2]), np.cos(self.mistr.poloha[2])]])
        matice_rotace_otrok = np.array([[np.cos(self.otrok.poloha[2]), np.sin(self.otrok.poloha[2])], [-np.sin(self.otrok.poloha[2]), np.cos(self.otrok.poloha[2])]])
        matice_vazby = np.dot(matice_rotace_mistr, np.array([[0,-1],[1,0]]))
        self.otrok.poloha[0:2] = self.mistr.poloha[0:2] + np.dot(matice_rotace_mistr, self.LokalMistr) + np.dot(matice_vazby, self.LokalMistr/np.linalg.norm(self.LokalMistr)) * self.RelativníPoloha - np.dot(matice_rotace_otrok, self.LokalOtrok)

    def zmlať(self,x):
        self.otrok.poloha[2]=self.mistr.poloha[2] - self.deltafi
        self.RelativníPoloha=x
        matice_rotace_mistr = np.array([[np.cos(self.mistr.poloha[2]), -np.sin(self.mistr.poloha[2])], [np.sin(self.mistr.poloha[2]), np.cos(self.mistr.poloha[2])]])
        matice_rotace_otrok = np.array([[np.cos(self.otrok.poloha[2]), -np.sin(self.otrok.poloha[2])], [np.sin(self.otrok.poloha[2]), np.cos(self.otrok.poloha[2])]])
        matice_vazby = np.dot(matice_rotace_mistr, np.array([[0,-1],[1,0]]))
        self.otrok.poloha[0:2] = self.mistr.poloha[0:2] + np.dot(matice_rotace_mistr, self.LokalMistr) + np.dot(matice_vazby, self.LokalMistr/np.linalg.norm(self.LokalMistr)) * self.RelativníPoloha - np.dot(matice_rotace_otrok, self.LokalOtrok)  

class Vetknutí(Vazba):
    def __init__(self,jméno,těleso1,těleso2,LokalMistr,LokalOtrok,deltafi=None):
        super().__init__(jméno,těleso1,těleso2)
        self.LokalMistr=LokalMistr
        self.LokalOtrok=LokalOtrok
        self.RelativníPoloha = 0
        if deltafi is None:
            self.deltafi=self.mistr.poloha[2]-self.otrok.poloha[2]
        else:
            self.deltafi=deltafi

    def zmlať(self,x):
        self.otrok.poloha[2]=self.mistr.poloha[2] - self.deltafi
        e=self.otrok.poloha[0:2] +np.array([[np.cos(self.otrok.poloha[2]), -np.sin(self.otrok.poloha[2])], [np.sin(self.otrok.poloha[2]), np.cos(self.otrok.poloha[2])]]) @ self.LokalOtrok - self.mistr.poloha[0:2] - np.array([[np.cos(self.mistr.poloha[2]), -np.sin(self.mistr.poloha[2])], [np.sin(self.mistr.poloha[2]), np.cos(self.mistr.poloha[2])]]) @ self.LokalMistr
        self.otrok.poloha[0:2]-=(e)

class ObecnáVazba(Vazba):
    def __init__(self,jméno,těleso1,těleso2,LokalMistr,LokalOtrok):
        super().__init__(jméno,těleso1,těleso2)
        self.LokalMistr=LokalMistr
        self.LokalOtrok=LokalOtrok

class FixaceAbs:
    def __init__(self,jméno_tělesa,poloha,souřadnice):
        self.jméno_tělesa=jméno_tělesa
        self.poloha=poloha
        self.souřadnice=souřadnice

        if not (souřadnice == "x" or souřadnice == "y" or souřadnice == "fi"):
            raise ValueError("Souřadnice musí být 'x', 'y' nebo 'fi'.")

class FixaceRel:
    def __init__(self,jméno_vazby,poloha):
        self.jméno_vazby=jméno_vazby
        self.poloha=poloha

class Mechanismus:
    def __init__(self,jméno):
        self.jméno=jméno
        self.tělesa=[]
        self.vazby=[]
        self.rámy=[]
        self.topologie=[]
        self.fixace=[]
        self.poradi_vazeb=[]
        self.cile=[]

    def Zajeb(self,rám):
        self.rámy.append(rám)

    def Najeb(self,těleso):
        self.tělesa.append(těleso)

    def Svaž(self,vazba):
        self.vazby.append(vazba)
        self.topologie.append((vazba.mistr.jméno,vazba.otrok.jméno))

    def Fixace(self,fixace):
        self.fixace.append(fixace)

    def TopologickáAnalýza2(self,cilovejmeno):
        for i in range(len(self.vazby)):
            if self.topologie[i][0] == cilovejmeno:
                if cilovejmeno in self.cile:
                    raise ValueError("Detekována neplatná topologie (Master Double Slave)")
                if self.vazby[i].jméno in self.poradi_vazeb:
                    raise ValueError("Detekováno cyklické pořadí vazeb")
                else:
                    self.poradi_vazeb.append(self.vazby[i].jméno)
                self.TopologickáAnalýza2(self.topologie[i][1])

    def TopologickáAnalýza(self):
        self.cile = []
        self.poradi_vazeb = []
        for i in range(len(self.tělesa)):
            k=0
            for j in range(len(self.vazby)):
                if self.tělesa[i].jméno == self.topologie[j][1]:
                    k+=1
                    if k == 2:
                        self.cile.append(self.tělesa[i].jméno)
        for i in range(len(self.rámy)):
            self.TopologickáAnalýza2(self.rámy[i].jméno)
    
    def NarovnejSe(self,relativní=None):
        if relativní is None:
            rel=[]
            for i in range(len(self.poradi_vazeb)):
                for j in range(len(self.vazby)):
                    if self.poradi_vazeb[i] == self.vazby[j].jméno:
                        rel.append(self.vazby[j].RelativníPoloha)
            relativní=rel
        for i in range(len(self.poradi_vazeb)):
            for j in range(len(self.vazby)):
                if self.vazby[j].jméno == self.poradi_vazeb[i]:
                    if self.vazby[j].mistr.parentclass == "Těleso":
                        for k in range(len(self.tělesa)):
                            if self.tělesa[k].jméno == self.vazby[j].mistr.jméno:
                                self.vazby[j].mistr=self.tělesa[k]
                    self.vazby[j].zmlať(relativní[i])
                    for k in range(len(self.tělesa)):
                            if self.vazby[j].otrok.jméno == self.tělesa[k].jméno:
                                self.tělesa[k]=self.vazby[j].otrok

    def Chyba(self):
        lamda = 1
        eps = 0
        for i in range(len(self.fixace)):
            if self.fixace[i].__class__.__name__ == "FixaceAbs":
                for j in range(len(self.tělesa)):
                    if self.fixace[i].jméno_tělesa == self.tělesa[j].jméno:
                        if self.fixace[i].souřadnice == "x":
                            eps+=(self.tělesa[j].poloha[0]-self.fixace[i].poloha[0])**2
                        elif self.fixace[i].souřadnice == "y":
                            eps+=(self.tělesa[j].poloha[1]-self.fixace[i].poloha[1])**2
                        elif self.fixace[i].souřadnice == "fi":
                            eps+=(self.tělesa[j].poloha[2]-self.fixace[i].poloha[2])**2
            if self.fixace[i].__class__.__name__ == "FixaceRel":
                for j in range(len(self.vazby)):
                    if self.fixace[i].jméno_vazby == self.vazby[j].jméno:
                        eps+=(self.fixace[i].poloha-self.vazby[j].RelativníPoloha)**2
        eps=eps*lamda
        for i in range(len(self.cile)):
            for j in range(len(self.tělesa)):
                for k in range(len(self.vazby)):
                    if self.tělesa[j].jméno == self.cile[i] and self.vazby[k].otrok.jméno == self.cile[i]:
                        eps+=np.linalg.norm(self.tělesa[j].poloha-self.vazby[k].otrok.poloha)**2
        print(eps)
        return eps
 
    def CilovaFunkce(self,x):
        self.NarovnejSe(x)
        return self.Chyba()

    def NajdiPolohu(self):
        rels = []
        for i in range(len(self.poradi_vazeb)):
            for j in range(len(self.vazby)):
                if self.poradi_vazeb[i] == self.vazby[j].jméno:
                    rels.append(self.vazby[j].RelativníPoloha)

        vets = []
        for i in self.poradi_vazeb:
            for j in self.vazby:
                if i == j.jméno and j.__class__.__name__ == "Vetknutí":
                    vets.append(i)


        bound = []
        for i in self.poradi_vazeb:
            if i in vets:
                bound.append((0.0,0.0))
            else:
                bound.append((None,None))


        self.NarovnejSe(rels)
        optim = sp.optimize.minimize(self.CilovaFunkce,rels,method = "SLSQP",bounds=bound)
        rels = optim.x
        self.NarovnejSe(rels)

    def Kresli(self, ax = None):
        show_plot = ax is None
        if ax is None:
            ax = plt.gca()

        ax.clear()

        for i in range(len(self.tělesa)):
            self.tělesa[i].kresli(ax)

        

        for i in range(len(self.rámy)):
            self.rámy[i].kresli(ax)

        for i in range(len(self.vazby)):
                self.vazby[i].kresli(ax)

        ax.set_aspect('equal', adjustable='box')
        if show_plot:
            plt.show()

    def Zabij(self,ID):
        if ID[0] == "#":
            self.fixace.pop(int(ID[1:]))
        else:
            j = []
            for i in range(len(self.tělesa)):
                if self.tělesa[i].jméno == ID:
                    j.append(i)
            j=j[::-1]
            for i in j:
                k = []
                for l in range(len(self.fixace)):                    
                    if self.fixace[l].__class__.__name__ == "FixaceAbs":
                        if self.fixace[l].jméno_tělesa == ID:
                            k.append(l)
                k = k[::-1]
                for l in k:
                    self.fixace.pop(l)
                self.tělesa.pop(i)

            j = []
            for i in range(len(self.vazby)):
                if self.vazby[i].jméno == ID or self.vazby[i].otrok.jméno == ID or self.vazby[i].mistr.jméno == ID:
                    j.append(i)
            j=j[::-1]
            for i in j:
                k = []
                for l in range(len(self.fixace)):                    
                    if self.fixace[l].__class__.__name__ == "FixaceRel":
                        if self.fixace[l].jméno_vazby == self.vazby[i].jméno:
                            k.append(l)
                k = k[::-1]
                for l in k:
                    self.fixace.pop(l)
                self.vazby.pop(i)
                self.topologie.pop(i)
                

            j = []
            for i in range(len(self.rámy)):
                if self.rámy[i].jméno == ID:
                    j.append(i)
            j = j[::-1]

            for i in j:
                self.rámy.pop(i)

        self.TopologickáAnalýza()

        