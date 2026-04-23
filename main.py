class Studente:
    def __init__(self, nome, cognome, eta, matricola):
        self.nome = nome
        self.cognome = cognome
        self.eta = eta
        self.matricola = matricola
        self.voti = []

    def presentati(self):
         print(f"Ciao, mi chiamo {self.nome} {self.cognome}, ho {self.eta} anni e la mia matricola è {self.matricola}.")

    def aggiungi_voto(self, voto):
        self.voti.append(voto)
        print(f"Voto {voto} aggiunto alla lista dei voti di {self.nome} {self.cognome}.")
        
    def calcola_media(self):
        if len(self.voti) == 0:
            print("Nessun voto presente per calcolare la media.")
        else:
            media = sum(self.voti) / len(self.voti)
            print(f"La media dei voti di {self.nome} {self.cognome} è {media}.")
        
    def studia(self, ore):
        print(f"{self.nome} {self.cognome} ha studiato per {ore} ore.")

studente1 = Studente("Paola", "D'agostino", 28, "UNI001")
studente2 = Studente("Ludovica", "Zacheo", 22, "UNI002")

studente1.presentati()
studente1.aggiungi_voto(28)
studente1.aggiungi_voto(30)
studente1.calcola_media()
studente1.studia(3)

studente2.presentati()
studente2.aggiungi_voto(25)
studente2.aggiungi_voto(27)
studente2.calcola_media()
studente2.studia(4)


   

