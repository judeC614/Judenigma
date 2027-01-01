JUDE ENIGMA (Jude's Enigma Machine)

Overview:
    Hello! My name is Jude Calope. I am a Computer Science student studying at the School of Arts and Sciences at Rutgers New Brunswick and this is my Enigma Machine!
    I wanted to make this, not only as a proof of my coding skills, but to be able to test the most infamous encryption tactic in history against modern encryption. I want to be able to pick apart the flaws and learn why we don't use Enigma in standard practice.


How Enigma works:
    Enigma has 2 main encryptors, the plugboard and the rotors
    Rotors:
        Enigma works with 3 rotors, they have 2 main mechanisms.
        First is the shifters/rotations: 
            Every key press rotates rotor 1, 
            every 26 r1 rotations, rotor 2 gets rotated, 
            every 26 r2 rotations, r3 gets rotated.
        Second is the presets:
            Enigma had daily instructions, depending on the day the settings were changed.
            One of the adjustments was the rotor presets.
            An example would be: 14,23,1 or shift r3 to 14, r2 to 23, and r1 to 1.

    Plugboard:
        There's also a plugboard which is two letters that get grouped together, at the beginning or end. 
            ex. If A is pressed and theres a plug from A to Z, that A gets turned into a Z before going to the rotors.
                If the rotors return A, it runs through the plugboard to turn that A into a Z.
                This is also true vice versa.
    
    Enigma Keypress Pipeline:
        Key press sends electricity to the plugboard, it checks for a plug, if none then carry on, if there is one then it switches the letter. Then it gets sent to the rotor, there are 3 rotors in total. It makes its way, 123 then 321. Then it gets sent back to the plugboard, checks for a plug, then lights up the letter. 
