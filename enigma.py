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

#plugboard = open("plugboardIN.txt", "r", encoding="utf-8")


#sample (eventually these would be input from user)
r1 = rotors()
r1.shifter+=23
print(r1.shifter)
r2 = rotors()
r2.shifter+=2
print(r2.shifter)
r3 = rotors()
r3.shifter+=10
print(r3.shifter)
test = 1

#one letter pipeline
#if statement is for loop arounds so we dont go OOB
#instead of rewriting whole arr for rotations, just use a shifter variable

#rotor1
if test+r1.shifter>=26:
    test = r1.letters[test+r1.shifter-26]
else:
    test = r1.letters[test+r1.shifter]
print (r1.letters[test])

#rotor2
if test+r2.shifter>=26:
    test = r2.letters[test+r2.shifter-26]
else:
    test = r2.letters[test+r2.shifter]
print (r2.letters[test])

#rotor3
if test+r3.shifter>=26:
    test = r3.letters[test+r3.shifter-26]
else:
    test = r3.letters[test+r3.shifter]
print (r3.letters[test])

#first loop to the third done, now backwards

#rotor3
test = r3.letters[test+r3.shifter]
print(test)

#rotor2
if test+r2.shifter>=26:
    test = r2.letters[test+r2.shifter-26]
else:
    test = r2.letters[test+r2.shifter]
print (r2.letters[test])

#rotor1
if test+r1.shifter>=26:
    test = r1.letters[test+r1.shifter-26]
else:
    test = r1.letters[test+r1.shifter]
print(r1.letters[test])