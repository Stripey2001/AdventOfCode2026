Input = []
LineReader = open("input.txt","r")
for line in LineReader:
    Input.append(line)

Log = [[100,1000000000]]
for line in Input:
    Found=False
    for Line in Log:
        if int(line)==Line[1]:
            Line[0]+=1
            Found=True
    if Found is False:
        Log.append([1,int(line)])
st=5
sta=0
nd=5
nda=0
rd=5
rda=0

for Line in Log:
    if Line[0]<st:
        rda=nda
        nda=sta
        rd=nd
        nd=st
        st=Line[0]
        sta=Line[1]
    elif Line[0]<nd:
        rda=nda
        rd=nd
        nd=Line[0]
        nda=Line[1]
    elif Line[0]<rd:
        rda=Line[1]
        rd=Line[0]

print(sta*nda*rda)
