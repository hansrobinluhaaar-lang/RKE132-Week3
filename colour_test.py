from colorama import Fore, Style 
#Kirjuta programm, mis küsib kasutajalt tema lemmikvärvi ja väljastab selle põhjal tema tempermandi.

#punane --> energiline
#roosa --> romantik
#roheline --> rahulik
#sinine --> keskendunud
#muud --> imeline ükssarvik

color = input("Mis on su Lemmikvärv?").lower() #PUNANE --> punane
#if color == "punane":
#    print("Sa oled energiline!")
#elif color == "roosa":
#    print("Sa oled romantik!")
#elif color == "roheline":
#    print("Sa oled rahulik!")
#elif color == "sinine":
#    print("Sa oled keskendunud!")
#else:
#    print("Sa oled imeline ükssarvik!")

match color:
    case "punane":
        print(Fore.RED + "Sa oled energiline!" + Style.RESET_ALL)
    case "roosa":
        print(Fore.MAGENTA + "Sa oled romantik!" + Style.RESET_ALL)
    case "roheline":
        print(Fore.GREEN + "Sa oled rahulik!" + Style.RESET_ALL)
    case "sinine":
        print(Fore.BLUE +  "Sa oled keskendunud!" + Style.RESET_ALL)
    case _:
        print(Fore.CYAN + "Sa oled imeline ükssarvik!" + Style.RESET_ALL)
        

