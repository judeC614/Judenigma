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

#plugboard = open("plugboardIN.txt", "r", encoding="utf-8")

r1 = rotors()
r1.shifter = 4

