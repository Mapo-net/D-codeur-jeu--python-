import random 

#variables utilisées
Rules = "Le codificateur choisit les couleurs de 4 pions parmi 6 couleurs disponibles : jaune, bleu, rouge, vert, blanc, noir. \nIl peut choisir une même couleur pour plusieurs pions. \nLe décodeur doit trouver le code en 12 tentatives au plus. \n\nA la fin de chaque tentative, le codificateur réagit à la proposition du décodeur en indiquant :\n\tLe nombre de pions parfaits qu’elle comporte. Un pion parfait est un pion qui a la bonne couleur et qui est placé au bon endroit.\n\tLe nombre de pions partiellement parfait qu’elle comporte. Un pion partiellement parfait est un pion qui a la bonne couleur mais qui est placé au mauvais endroit.\n\tLe décodeur remporte la partie s’il parvient à trouver le code avant l’expiration des 12 tentatives autorisées. Dans le cas contraire, c’est le codificateur qui gagne.\n"
Colors = ["jaune","bleu","rouge","vert","blanc","noir"]
PlayerColors = ["jaune","bleu","bleu","bleu"]
ComputerColors = ["jaune","blanc","jaune","vert"]
TurnMax = 12
Turn = 0
PlayerOption = ""
ExactColor = 0
ApproximativeColor = 0
CheckColorC = []
CheckColorP = []

Menu1 = "Menu 1\n1: Mode console (ligne de commande)\n2: Mode graphique\n3: quitter"
Menu2 = "Menu 1\n1: jouer\n2: afficher les règles\n3: quitter"

#premier menu
print(Menu1)
PlayerOption = int(input("votre choix : "))

#jeu en mode console
if PlayerOption == 1 :

    
    #menu console
    print(Menu2)
    PlayerOption = int(input("votre choix : "))
    while PlayerOption != 3 :
    #jouer
        if PlayerOption == 1 :
            #ordinateur pioche
            Turn = 0
            print("couleur disponible : jaune, bleu, rouge, vert, blanc, noir\n")
            for i in range(4) :
                ComputerColors[i] = Colors[random.randrange(0,6)]
            print(ComputerColors)

            while Turn < TurnMax :
                #joueur joue
                for i in range(4):
                    PlayerColors[i] = input("entrer votre couleur n°%s :)"%(i+1))

                ExactColor = 0
                ApproximativeColor = 0
                CheckColorC = ComputerColors.copy()
                CheckColorP = PlayerColors.copy()

                #compare les couleurs 
                if PlayerColors == ComputerColors : 
                    print("vous avez gagnez")
                    Turn = TurnMax
                elif Turn == TurnMax : print("vous avez perdu les couleurs étaient : %s" %(ComputerColors))
                else :
                    for i in range(4) :
                        if PlayerColors[i] == ComputerColors[i] : 
                            ExactColor += 1
                            CheckColorC.remove(PlayerColors[i])
                            CheckColorP.remove(PlayerColors[i])
              
                    for i in range(len(CheckColorP)) :
                        if CheckColorC.count(CheckColorP[i]) :
                            ApproximativeColor += 1
                            CheckColorC.remove(CheckColorP[i])

                    print("%s couleur exact\n%s couleur approximative" %(ExactColor,ApproximativeColor))

        else :
            print(Rules)

        print(Menu2)
        PlayerOption = int(input("votre choix : "))

#jeu en mode graphique
elif PlayerOption == 2 :
    print("fin")


            
