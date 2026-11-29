from random import shuffle

'''
if:
20: linear
30: trigonal planar
31: bent
40; tetrahedral
41: trigonal pyramidal
42: linear **
50: trigonal bipyramidal
51: t shape **
52: seesaw**
53: bent
54: (missing)
60: octahedral 
61: t shape **
62: square pyramidal **
63: linear **
64: bent **
'''

molecular = {
    "20": "linear",
    "30": "trigonal planar",
    "31": "bent",
    "40": "tetrahedral",
    "41": "trigonal pyramidal",
    "42": "bent",
    "50": "trigonal bipyramidal",
    "51": "seesaw",
    "52": "t shaped",
    "53": "linear",
    "60": "octahedral",
    "61": "square pyramidal",
    "62": "square planar",
    "63": "t shaped",
    "64": "linear",
}


print('VSEPR question generator')
max= int(input('How many questions do you want? \n'))
#NOTE: there are only 15 questions in the set currently (15 VSEPR). Any beyond 15 are duplicates. 


score = 0
count = 0
stuff = (list(molecular.keys()))
shuffle(stuff)
while count< max:
    temp = stuff.pop() #remove final element
    print(list(molecular.keys()))
    print(str(count + 1) + "/" + str(max) + ": Molecular geometry of a molecule with " + str(temp[0]) + " electron clouds and " + str(temp[1]) + " lone pairs: ")
    user = input("")
    if user == molecular[temp]:
        input('Correct')
        score += 1
    else:
        input('Incorrect. Right answer: ' + str(molecular[temp]))
    count += 1
    if not stuff: #regenerate it
        stuff = list(molecular.keys())
        shuffle(stuff)
    print("\x1B[2J\x1B[H") #clear screen esc. code (apparently)
    #subprocess.run(['clear'])#clear screen

print('Score: ' + str(score) + '/' + str(max))