#-*-coding:utf8-*

#creation de la classe animal
class Animal:
    """classe representant un animal"""
    def __init__(self,name,race,age):
        self.name=name
        self.race=race
        self.age=age
    def display(self):
        print("L'animal {} est de race {} avec un age de {} ans ".format(self.name,self.race,self.age))
    def calculerAge(self):
        if self.race == "Chien":
            self.age=self.age * 7
            print("L'age du chien est ",self.age," annees")
        else:
            print("L'age de l'oiseau est ",self.age," annees")
        

class Chien(Animal):
    def __init__(self,name,age,jouet):
        super().__init__(name,"Chien",age)
        self.jouet=jouet
    def displaydog(self):
        super().display()
        print("le jouet preferer du chien est {}".format(self.jouet))
        super().calculerAge()


class Bird(Animal):
    def __init__(self, name, age,taille):
        super().__init__(name,"Bird",age)
        self.taille=taille
    def displaybird(self):
        super().display()
        print("La taille de l'oiseau est {} m:".format(self.taille))
        super().calculerAge()
        
if __name__ == "__main__":
    #creer une instance de chien

    c=Chien("Rex",2,"Saut en longueur")
      #afficher les informations sur le chien
    print("Le nom du chien:",c.name)
    #c.calculerAge()
    c.displaydog()
    #creer une instance de oiseau
    o=Bird("Faucon",3,5)
    #afficher les informations sur l'oiseau
    print("le nom de l'oiseau:",o.name)
    o.displaybird()
    