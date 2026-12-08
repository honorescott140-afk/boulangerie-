nom = ["salue","bonjour"]  
salutation = input("Bonjour je suis un Chatbot creer par Honorus; quel est votre nom: ")
salutation = str(salutation)  
demande = input(f"Bonjour {salutation}; comment puis-je vous aider aujoudhuit?: ")
for noms in nom:
    if "salue" in noms:
        print(f"bonjour {salutation}")
    elif "bonjour" in noms:
        print("Bonjour comment je peux vous aider aujourd'hui")
    else:
        print("je ne suis pas programmer pour faire ça")
    