distance=0
day=0
end=180
odd=12
even=11
rest=0
while distance<end:
    day+=1
    if day%3==0:
        walking_distance=rest
    elif day%2==1:
        walking_distance=odd
    else:
        walking_distance=even
    distance=distance+walking_distance
print("ต้องใช้เวลา",day,'วัน')