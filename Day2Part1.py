Input = ""
LineReader = open("Day2Input.txt","r")
for line in LineReader:
    Input=line

Route=[]

for Character in Input:
    if Character=="r":
        Route.append(1)
    elif Character=="o":
        Route.append(2)
    elif Character=="y":
        Route.append(3)
    elif Character=="g":
        Route.append(4)
    elif Character=="b":
        Route.append(5)
    elif Character=="v":
        Route.append(6)

Current=1
Distance=0
for i in range(0,len(Route)):
    temp=Route[i]-Current
    if temp<1:
        temp=6+temp
    Distance+=temp
    Current=Route[i]
print(Distance)
