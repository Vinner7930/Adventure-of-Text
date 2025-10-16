#!/usr/bin/python3

import os
import time
import random
import assets #eigene lib
import endings #eigene lib

#os.system('clear')
class player:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        self.age = int(self.age)

    def NameAge(self):
        self.name =input("Wie heißt du?:")
        self.age =input("Wie alt bist du?:")

    def Info(self):
        print(self.name + self.age)

class princes:
    def __init__(self,name,age):
        self.name = name
        self.age =age

    def Name(self):
        self.name=input("wie heißt sie?")

def LeerZeile():
    print("")
class question:
    def __init__(self,option):
        self.option = option
        
    def JaNeinF(self):
        print("1. Ja")
        print("2. Nein")
        self.option =input("Antwort:")
Fr = question(0) 
Player = player("vinner",7930)
Princes= princes("Gertruth",18)

#Code
assets.welcome()
Player.NameAge()
Player.Info()
Player.age = int(Player.age)
if Player.age > 49:
    endings.too_old()
    os._exit(0)

assets.castel1()
LeerZeile()
print("     Heute feiert der König mit seiner Familie einen Ball")
time.sleep(7)
LeerZeile()
print("Möchtes du den Ball besuchen?:")
Fr.JaNeinF()
#os.system('clear')
Fr.option =int(Fr.option)
if Fr.option == 2:
    assets.skull()
    print("Komm schon nicht immer ist es ein Ending")
    time.sleep(10)
    os.system('clear')
assets.welcome()