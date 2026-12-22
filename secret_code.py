def CODE(input):
    result=""
    for i in input:
        if i==0:
            result+="5"
        elif i==1:
            result+="6"
        elif i==2:
            result+="7"
        elif i==3:
            result+="8"
        elif i==4:
            result+="9"
        elif i==5:
            result+="0"
        elif i==6:
            result+="1"
        elif i==7:
            result+="2"
        elif i==8:
            result+="3"
        elif i==9:
            result+="4"
    return result
print(CODE([5,6,7,8]))