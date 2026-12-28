import string as str

#alphabet global constant
CONST_alphabet = str.ascii_uppercase



#rotors struct
#each enigma machine came with 3 rotors
#predetermined instructions would be the shifter
#basically a caeser shuffle
class rotors:
    letters = [i for i in range(26)]
    shifter = 0

#plugboard string
#2 letters next to eachother will be paired ex. AYXLEQ: A to Y, Y to A, X to L, L to X, etc..
#no plugboard file yet, so for now there will be no plugboard input
def grabPlugStr():
    plugboard = open("plugboardIN.txt", "r", encoding="utf-8")
    return plugboard


#sample (eventually these would be input from user)
def initializeRotor(shift):
    r = rotors()
    r.shifter+=shift
    print(r.shifter)
    return r

#one letter pipeline
#if statement is for loop arounds so we dont go OOB
#instead of rewriting whole arr for rotations, just use a shifter variable
def oneletter(test, rotor):
#rotor spin
    if test+rotor.shifter>=26:
        test = rotor.letters[test+rotor.shifter-26]
    else:
        test = rotor.letters[test+rotor.shifter]
    print (rotor.letters[test])
    return test

#main

