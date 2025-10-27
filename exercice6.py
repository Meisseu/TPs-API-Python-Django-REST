# Exercice 6: Conversion de température Celsius et Fahrenheit

def celsius_to_fahrenheit(celsius):
    """Convertit Celsius en Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convertit Fahrenheit en Celsius"""
    return (fahrenheit - 32) * 5/9

def convertir_temperature():
    """Fonction principale pour la conversion de température"""
    print("=" * 60)
    print("CONVERTISSEUR DE TEMPÉRATURE")
    print("=" * 60)
    print("Formats acceptés: 45F, 102C, 25.5f, 30.2c")
    print("Exemples: 45F, 102C, 25.5f, 30.2c")
    print("-" * 60)
    
    while True:
        try:
            temp = input("Saisissez la température que vous souhaitez convertir ? (e.g., 45F, 102C etc.) : ")
            
            if not temp:
                print("Veuillez entrer une température valide.")
                continue
                
            # Extraire la valeur numérique et l'unité
            temp = temp.strip().upper()
            
            # Trouver la dernière lettre pour identifier l'unité
            for i in range(len(temp) - 1, -1, -1):
                if temp[i].isalpha():
                    valeur_str = temp[:i]
                    unite = temp[i]
                    break
            else:
                print("Format invalide. Utilisez le format: nombre + unité (C ou F)")
                continue
            
            # Convertir la valeur en float
            try:
                valeur = float(valeur_str)
            except ValueError:
                print("La valeur numérique n'est pas valide.")
                continue
            
            # Effectuer la conversion
            if unite == 'C':
                fahrenheit = celsius_to_fahrenheit(valeur)
                print(f"La température en Fahrenheit est de {fahrenheit:.1f} degrés.")
            elif unite == 'F':
                celsius = fahrenheit_to_celsius(valeur)
                print(f"La température en Celsius est de {celsius:.1f} degrés.")
            else:
                print("Unité invalide. Utilisez C pour Celsius ou F pour Fahrenheit.")
                continue
                
            print("-" * 60)
            
            # Demander si l'utilisateur veut continuer
            continuer = input("Voulez-vous convertir une autre température ? (o/n): ").lower()
            if continuer not in ['o', 'oui', 'y', 'yes']:
                break
                
        except KeyboardInterrupt:
            print("\n\nProgramme interrompu par l'utilisateur.")
            break
        except Exception as e:
            print(f"Erreur: {e}")
            print("Veuillez réessayer avec un format valide.")

if __name__ == "__main__":
    convertir_temperature()
