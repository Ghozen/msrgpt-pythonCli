#!/usr/bin/env python



import argparse
import requests

parser = argparse.ArgumentParser(description="Récupere les entêtes HTTP d'une URL")
parser.add_argument("-u", "--url", help="Specifier le site; ex: https://example.com ")

args = parser.parse_args()

try :
    response = requests.get(args.url)
    print("Entêtes reçus :")
    #print(("{}").format(response.headers))

    for key, value in response.headers.items():
        print(f"{key} : {value}")

except Exception as e:
    print(f"Erreur : {e}")


