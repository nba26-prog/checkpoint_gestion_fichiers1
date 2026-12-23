import math

def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ZeroDivisionError("Division par zéro impossible.")
    else:
        return a / b

def puissance(a, b):
    return a ** b

def racine(a, b):
    if a < 0:
        raise ValueError("Racine carrée impossible pour un nombre négatif.")
    else:
        return math.sqrt(a)

def logarithme(a, b):
    if a <= 0:
        raise ValueError("Le logarithme n'est défini que pour les nombres strictement positifs.")
    else:
        return math.log(a)


class Calculatrice:
    def __init__(self):
        self.operations = {
            "+": addition,
            "-": soustraction,
            "*": multiplication,
            "/": division
        }

    def add_operation(self, symbole, fonction):
        self.operations[symbole] = fonction

    def calculate(self, a, symbole, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Erreur : les valeurs doivent être des nombres.")
            raise TypeError("Valeurs non numériques.")
        if symbole not in self.operations:
            print("Erreur : opération invalide.")
            raise ValueError("Opération invalide.")
        fonction = self.operations[symbole]
        return fonction(a, b)


calc = Calculatrice()
calc.add_operation("**", puissance)
calc.add_operation("sqrt", racine)
calc.add_operation("log", logarithme)

while True:
    try:
        a = float(input("Premier nombre : "))
        symbole = input("Opération (+, -, *, /, **, sqrt, log) : ")
        b = float(input("Deuxième nombre : "))
        resultat = calc.calculate(a, symbole, b)
        print("Résultat :", resultat)
    except (ValueError, ZeroDivisionError, TypeError) as erreur:
        print("Erreur :", erreur)

    reponse = input("Continuer ? (o/n) : ")
    if reponse == "n":
        break