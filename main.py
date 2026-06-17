import sys

from business.client_manager import menu_clients
from business.account_manager import menu_accounts

def main_menu():
    while True:
        print("\n --- Boursorama ----")
        print("1. Gestion des clients")
        print("2. Gestion des comtpes")
        print("0. Quitter")

        main_choice = input("Votre choix: ")
        match main_choice:
            case "1":menu_clients()
            case "2":menu_accounts()
            case "0":sys.exit()
            case _: print("choix invalide !")


if __name__ == '__main__':
    main_menu()
