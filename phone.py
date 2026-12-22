battery_allphone = [89,49,78,50,99,100]
rest = [3,5,2,20,5,7]
battery_drop = [0.2,0.4,0.5,0.8,1,1]
call = [5, 2, 3, 1, 2, 3]

time = []  
for i in range(6):
    battery = battery_allphone[i]
    minutes = 0

    while battery > 0:
        for j in range(rest[i]):
            minutes += 1
            battery -= battery_drop[i]

            if battery <= 0:
                break
        if battery <= 0:
            break
        minutes += 1
        battery -= battery_drop[i] + (battery_drop[i] * call[i])
    time.append(minutes)
for i in range(6):
    print("เครื่องที่", i + 1, "แบตหมดใน", time[i], "นาที")
print("แบตหมดเร็วที่สุดคือ เครื่องที่", time.index(min(time)) + 1)
print("แบตอยู่นานที่สุดคือ เครื่องที่", time.index(max(time)) + 1)