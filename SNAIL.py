up_level=3
slide_down=1.5
distance=0
day=0
while distance < 57:
    distance += up_level
    distance -= slide_down
    if distance >= 57:
        break
    day +=1
print(day)
 
