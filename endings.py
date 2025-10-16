#!/usr/bin/python3
import assets
import time
import os

class pipi():
    def __init__(self,txt):
        self.txt = txt

    def Write_endings(self):
        with open("recived-endings.txt","a") as f:
            f.write(self.txt)

def Info_endings():
    with open("recived-endings.txt") as f:
        print(f.read())

def too_old():
    os.system('clear')
    assets.skull()
    time.sleep(1)
    print("           Du bist zu alt!")
    print("         Die Princesin ist...")
    time.sleep(1)
    print("              !!!18!!!")
    time.sleep(5)
    os.system('clear')
    print("Du bekommst das'too old' ending")
    p1 = pipi("too old:")
    p1.Write_endings()
    Info_endings()
    del p1
