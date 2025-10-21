#!/usr/bin/python3
#@author: Vinner7930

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
  
def emptyLine(EmptyLines):
    for Ir in range(0,EmptyLines):
        print("")
    
def options_2(option1,option2):
    print("1." + option1)
    print("2." + option2)
    result = input("Antwort:")
    return int(result) 

def options_3(option1,option2,option3):
    print("1." + option1)
    print("2." + option2)
    print("3." + option3)
    result = input("Antwort:")
    return int(result)

Player = player("vinner",7930)
Princes= princes("Gertruth",18)

#Menu
assets.welcome()
emptyLine(1)
print("Optionen sind in ihren Zahlen anzugeben")
print("Ansonsten funktioniert es nicht")
emptyLine(2)
#Game
Player.NameAge()
Player.Info()
Player.age = int(Player.age)
if Player.age > 49:
    endings.too_old()
    os._exit(0)

assets.castel1()
emptyLine(1)
print("     Heute feiert der König mit seiner Familie einen Ball")
time.sleep(7)
emptyLine(2)
print("Möchtes du den Ball besuchen?:")
result = options_2("ja","nein")
if result == 2:
    assets.skull()
    print("Komm schon nicht immer ist es ein Ending")
    time.sleep(10)
os.system('clear')


assets.welcome()