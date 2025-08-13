#!/usr/bin/env python3




import argparse

parser = argparse.ArgumentParser(description="Notre simple script Python en CLI.")
parser.add_argument("nom", help="Ajouter le nom")
parser.add_argument("-a", "--age", type=int, help="Ajoute l'âge", default=0)

args = parser.parse_args()

print(f"Bonjour {args.nom}!")
print(("Bonjour {}").format(args.nom))

if (args.age):
    print(f"Votre âge est: {args.age} ans!")
else:
    print("veuillez entrer votre age")
