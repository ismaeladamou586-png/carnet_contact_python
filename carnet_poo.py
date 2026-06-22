class contact:
    def __init__(self, nom, num):
        self.nom = nom
        self.num = num

    def afficher(self):
        print(f"Nom : {self.nom}")
        print(f"Numero : {self.num}")


class carnet:
    def __init__(self):
        self.contacts = []

    def Ajouter(self, nom, num):
        new_contact = contact(nom, num)
        self.contacts.append(new_contact)

    def Rechercher(self):
        x = input("Entrer le nom ou le numero rechercher ")
        trouve = False
        for contact in self.contacts:
            if x == contact.nom or x == str(contact.num):
                contact.afficher()
                trouve = True
        if not trouve:
            print("Contact non existant !!")

    def afficher_tout(self):
        for contact in self.contacts:
            contact.afficher()
            
    def supprimer(self  ):
        nomx=input("Mettez le contact a supprimer")
        trouve=False
        for contact in self.contacts :
            if nomx==contact.nom or nomx==str(contact.num):
                trouve=True
                self.contacts.remove(contact)
                self.sauvegarder()
                print("Contact supprimer !!")
    def modifier(self):
        nomy=input("Mettez le contact a modifier: ")
        trouve=False 
        for contact in self.contacts:
            if nomy==contact.nom or nomy==str(contact.num):
                trouve=True
                while True:
                    try:
                        newnum=int(input("Entrer le nouveau numero : "))
                        break       
                    except ValueError:
                        print("le numero doit etres uniquement des chiffres")
                newnom=input("Entrer le nouveau nom  : ") 
                contact.num=newnum
                contact.nom=newnom
                self.sauvegarder()
                print("Contact modifier!!")
        if not trouve:
            print("Contact non existant !")                        
                             
                                                                 
    def sauvegarder(self):
        import json
        liste_dicts = []
        for c in self.contacts:
            liste_dicts.append({"nom": c.nom, "num": c.num})
        with open("contact.json", "w") as f:
            json.dump(liste_dicts, f, indent=4)

    def charger(self):
        import json
        try:
            with open("contact.json", "r") as f:
                liste_dicts = json.load(f)
            for d in liste_dicts:
                self.contacts.append(contact(d["nom"], d["num"]))
        except FileNotFoundError:
            print("Le fichier n'existe pas encore")
        except json.JSONDecodeError:
            print("Le fichier est vide ou corrompu")


def menu():
    print("== Carnet de contact ==")
    print("1.Ajouter ")
    print("2.Afficher ")
    print("3.Rechercher ")
    print("4.Supprimer")
    print("5.Modifier")
    print("0.Quitter.")
    choix = int(input("Entrer votre choix : "))
    return choix


mon_carnet = carnet()
mon_carnet.charger()

while True:
    choix = menu()
    if choix == 1:
        while True:
            try:
                num = int(input("Ajouter le numero : "))
                break
            except ValueError:
                print("le numero dois etres des chiffre")
        nom = input("Mettez le nom : ")
        mon_carnet.Ajouter(nom, num)
        mon_carnet.sauvegarder()
        print("Contact sauvegardé!")
    elif choix == 2:
        mon_carnet.afficher_tout()
    elif choix == 3:
        mon_carnet.Rechercher()
    elif choix==4:
        mon_carnet.supprimer()   
    elif choix==5:
        mon_carnet.modifier()        
    elif choix == 0:
        print("Au revoir")
        break
    else:
        print("Choix invalide")
