"Randomizer-In-Python"
import random
var1 = int(input("what do you wanna randomize? 1:Just numbers 2:Distances for games 3:Time"))
if var1 == 1:
    var2 = int(input("Lower limit of numbers"))
    var3 = int(input("Upper Limit of Numbers"))
    print(random.randint(var2, var3))
    print("thanks for using randomizer")
    print("-bluey")
elif var1 == 2:
    var2 = int(input("Which do you want to do? 1:Kilometres 2:Miles 3: Nautical Miles"))
    var3 = int(input("Lower limit of distance"))
    var4 = int(input("Upper Limit of Distance"))
    print(random.randint(var3, var4))
    if var2 == 1:
        print("Kilometres")
    elif var2 == 2:
        print("Miles")
    elif var2 == 3:
        print("Nautical Miles")
    else:
        print("Error 1: Incorrect/False Variable entered into input")
    print("thanks for using randomizer")
    print("-bluey")
elif var1 == 3:
    var2int = int(input("would you prefer to use: 1 (Seconds) 2 (Minutes) 3 (Hours) or 4 (Days)"))
    if var2int == 1:
        var2str = str("Seconds")
    elif var2int == 2:
        var2str = str("Minutes")
    elif var2int == 3:
        var2str = str("Hours")
    elif var2int == 4:
        var2str = str("Days")
    else:
        print("error; wrong input integer")
    var3 = int(input)
