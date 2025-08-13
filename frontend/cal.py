#!/usr/bin/env python3

"""
DESCRIPTION: fichier d'apprentissage de python
Auteur: Ghozerin KOUADIO
Cours: Python
Projet: Msrgpt

"""



import argparse

parser = argparse.ArgumentParser(description=" Notre simple script Python en CLI")
parser.add_argument("nbre1", type=int, help="Ajouter le premier nombre",default=0)
parser.add_argument("option", choices=["+", "-", "*", "/"], help= "Ajouter un signe d'operation")
parser.add_argument("nbre2", type=int, help="Ajouter le deuxième nombre", default=0)

args = parser.parse_args()

if(args.option=="+"):
    print(f"{args.nbre1} + {args.nbre2} = {args.nbre1 + args.nbre2}") 

elif(args.option=="-"):
    print(f"{args.nbre1} - {args.nbre2} = {args.nbre1 - args.nbre2}")

elif(args.option=="*"):
    print(f"{args.nbre1} * {args.nbre2} = {args.nbre1 * args.nbre2}")
 
elif(args.option=="/"):
    print(f"{args.nbre1} / {args.nbre2} = {args.nbre1 / args.nbre2}")
