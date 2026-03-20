#The Furnace Bot

#************Modules************************
import random
import os
os.system("cls")

#*************Variables*********************
List_of_Furnace_Bots=[]
Original_Bot_Furnace_Number = 0
Number_of_Generations = 5
RNum = int()
RNum2 = int()

#**************Functions********************
def GiveMeARandomNumberBetween(x,y):
    return random.randint(x, y)

def CreateAFurnaceBot1(Number_of_Gen):
    global RNum
    if Number_of_Gen == 0:
        RNum = GiveMeARandomNumberBetween(1,500)
        return [0,RNum]
    else:
        New_FB = [RNum]
        RNum = GiveMeARandomNumberBetween(1,500)
        New_FB.append(RNum)
        return New_FB


def CreateAFurnaceBot2(Number_of_Gen):
    global RNum2
    if Number_of_Gen == 0:
        RNum2 = GiveMeARandomNumberBetween(1,500)
        return [7,RNum2]
    else:
        New_FB = [RNum2]
        RNum2 = GiveMeARandomNumberBetween(1,500)
        New_FB.append(RNum2)
        return New_FB



#**************Creating_Bots**********************
for i in range(Number_of_Generations):
    a_Furnace_Bot = CreateAFurnaceBot1(i)
    List_of_Furnace_Bots.append(a_Furnace_Bot)
    a_Furnace_Bot = CreateAFurnaceBot2(i)
    List_of_Furnace_Bots.append(a_Furnace_Bot)
    RNum,RNum2 = RNum2,RNum

for i in range(GiveMeARandomNumberBetween(20,30)):
    random.shuffle(List_of_Furnace_Bots)


# ***************Finding_Original_bot********************
Given_bot=random.choice(List_of_Furnace_Bots)
while True:
    if Given_bot[0] == Original_Bot_Furnace_Number:
        print(Given_bot)
        break
    else:
        for a_bot in List_of_Furnace_Bots:
            if a_bot[1]==Given_bot[0]:
                # List_of_Furnace_Bots.remove(Given_bot)
                Given_bot = a_bot




for a_bot in List_of_Furnace_Bots:
    print(a_bot)