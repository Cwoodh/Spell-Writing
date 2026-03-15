import turtle as t
import math as m

heightWidth = 500
bgColour = "#F4EDDC"
penColour = "black"
penSpeed = 0
rAngle = 90
circSection = 3
circAngle = 12
circSteps = 30
thirAngle = (360 / 13)

t.mode("logo")
t.screensize(heightWidth,heightWidth,bgColour)
t.speed(penSpeed)
t.color(penColour)
t.fillcolor(penColour)

def spellSetUp():
    
    t.up()
    t.right(thirAngle * 1.5)
    t.forward(250)
    filledCircle()
    t.left(rAngle)
    t.right(thirAngle / 2)
    for i in range(12):
        t.forward(100)
        emptyCircle()
        t.left(rAngle)
        t.right(thirAngle * (i + 1.5))
    t.forward(100)
    t.seth(rAngle)

def emptyCircle():
    
    t.seth(thirAngle * 1.5)
    t.forward((circSection * circSteps) / (m.pi * 2))
    t.right(rAngle)
    t.back(circSection / 2)
    t.down()
    for i in range(circSteps):
        t.forward(circSection)
        t.right(circAngle)
    t.forward(circSection / 2)
    t.up()
    t.right(rAngle)
    t.forward((circSection * circSteps) / (m.pi * 2))

def filledCircle():
    
    t.seth(thirAngle * 1.5)
    t.forward((circSection * circSteps) / (m.pi * 2))
    t.right(rAngle)
    t.back(circSection / 2)
    t.down()
    t.begin_fill()
    for i in range(circSteps):
        t.forward(circSection)
        t.right(circAngle)
    t.forward(circSection / 2)
    t.end_fill()
    t.up()
    t.right(rAngle)
    t.forward((circSection * circSteps) / (m.pi * 2))

def writeStage(val,k):

    dist = 0
    distBack = 0
    distOne = 100
    distTwo = cosineRule(distOne,distOne,180 - thirAngle)
    distThree = cosineRule(distOne + sineRule(distOne,180 - (thirAngle * 2),thirAngle),distOne + sineRule(distOne,180 - (thirAngle * 2),thirAngle),180 - (thirAngle * 2))
    distFour = cosineRule(distOne + sineRule(distTwo,180 - (thirAngle * 3),thirAngle * 1.5),distOne + sineRule(distTwo,180 - (thirAngle * 3),thirAngle * 1.5),180 - (thirAngle * 3))
    distFive = cosineRule(distOne + sineRule(distThree,180 - (thirAngle * 4),thirAngle * 2),distOne + sineRule(distThree,180 - (thirAngle * 4),thirAngle * 2),180 - (thirAngle * 4))
    distSix = cosineRule(distOne + sineRule(distFour,180 - (thirAngle * 5),thirAngle * 2.5),distOne + sineRule(distFour,180 - (thirAngle * 5),thirAngle * 2.5),180 - (thirAngle * 5))
    
    match k:
        case 1:
            dist = distOne
        case 2:
            dist = distTwo
            distBack = distOne
        case 3:
            dist = distThree
            distBack = distTwo
        case 4:
            dist = distFour
            distBack = distThree
        case 5:
            dist = distFive
            distBack = distFour
        case 6:
            dist = distSix
            distBack = distFive

    t.seth(thirAngle * 1.5)
    for i in range(13):
        t.right(rAngle + ((thirAngle * k) / 2) + thirAngle * i)
        if val[i] == "1":
            t.down()
        t.forward(dist)
        t.up()
        t.seth(thirAngle * 1.5)
        t.left(rAngle - ((thirAngle * (k + 1) / 2) + thirAngle * i))
        t.forward(distBack)
        t.seth(thirAngle * 1.5)

def drawSpell(spellName):
    writeStage(valKey[valLevel.index(spellList[spellNames.index(spellName)][0])],1)
    writeStage(valKey[valSchool.index(spellList[spellNames.index(spellName)][1])],2)
    writeStage(valKey[valDamageType.index(spellList[spellNames.index(spellName)][2])],3)
    writeStage(valKey[valAreaType.index(spellList[spellNames.index(spellName)][3])],4)
    writeStage(valKey[valRange.index(spellList[spellNames.index(spellName)][4])],5)
    writeStage(valKey[valDuration.index(spellList[spellNames.index(spellName)][5])],6)

def cosineRule(b,c,angleA):
    bSqr = b ** 2
    cSqr = c ** 2
    aSqr = bSqr + cSqr - ( 2 * b * c * m.cos(m.radians(angleA)))
    a = m.sqrt(aSqr)
    return a

def sineRule(a,angleA,angleB):
    b = a / m.sin(m.radians(angleA)) * m.sin(m.radians(angleB))
    return b

valKey = ["0000000000000",
          "0000000000001",
          "0000000000011",
          "0000000000101",
          "0000000000111",
          "0000000001001",
          "0000000001011",
          "0000000001101",
          "0000000001111",
          "0000000010001",
          "0000000010011",
          "0000000010101",
          "0000000010111",
          "0000000011001",
          "0000000011011",
          "0000000011101",
          "0000000011111",
          "0000000100001",
          "0000000100011",
          "0000000100101",
          "0000000100111",
          "0000000101001",
          "0000000101011",
          "0000000101101",
          "0000000101111",
          "0000000110001",
          "0000000110011",
          "0000000110101",
          "0000000110111",
          "0000000111001",
          "0000000111011",
          "0000000111101",
          "0000000111111",
          "0000001000001",
          "0000001000011",
          "0000001000101",
          "0000001000111",
          "1111111111111"]

valLevel = [-1,0,1,2,3,4,5,6,7,8,9]
valSchool = ["Blank","Abjuration","Conjuration","Divination","Enchantment","Evocation","Illusion","Necromancy","Transmutation"]
valDamageType = ["None","Acid","Bludgeoning","Cold","Fire","Force","Lightning","Necrotic","Piercing","Poison","Psychic","Radiant","Slashing","Thunder"]
valAreaType = ["None","Cone (15)","Cone (30)","Cone (40)","Cone (60)","Cube (10)","Cube (100)","Cube (15)","Cube (150)","Cube (20)","Cube (200)","Cube (2500)","Cube (30)","Cube (40)","Cube (40000)","Cube (5)","Cube (5280)",
               "Cylinder (10)","Cylinder (20)","Cylinder (40)","Cylinder (5)","Cylinder (50)","Cylinder (60)","Line (100)","Line (50)","Line (60)","Line (90)","Sphere (10)","Sphere (100)","Sphere (15)","Sphere (20)","Sphere (30)",
               "Sphere (360)","Sphere (40)","Sphere (5)","Sphere (60)"]
valRange = ["Blank","1 Mile","10 Feet","100 Feet","120 Feet","150 Feet","30 Feet","300 Feet","5 Feet","500 Feet","500 Miles","60 Feet","90 Feet","Self","Sight","Special","Touch","Unlimited"]
valDuration = ["Instantaneous","1 Hour","1 Minute","1 Round","10 Days","10 Minutes","24 Hours","30 Days","7 Days","8 Hours","Special","Until Dispelled","Up To 1 Hour","Up To 1 Minute","Up To 1 Round","Up To 10 Minutes",
               "Up To 2 Hours","Up To 24 Hours","Up To 8 Hours"]

spellNames = ["Fireball","Shield","Counterspell","Detect Magic"]
spellList = [[3,"Evocation","Fire","Sphere (20)","150 Feet","Instantaneous"],
             [1,"Abjuration","None","None","Self","1 Round"],
             [3,"Abjuration","None","None","60 Feet","Instantaneous"],
             [1,"Divination","None","None","Self","Up To 10 Minutes"]]

spellSetUp()
t.pensize(5)

drawSpell("Fireball")

'''
writeStage(valKey[valLevel.index(3)],1)
writeStage(valKey[valSchool.index("Evocation")],2)
writeStage(valKey[valDamageType.index("Fire")],3)
writeStage(valKey[valAreaType.index("Sphere (20)")],4)
writeStage(valKey[valRange.index("150 Feet")],5)
writeStage(valKey[valDuration.index("Instantaneous")],6)
'''
