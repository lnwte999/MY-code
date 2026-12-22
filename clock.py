angle_close=0
time= input("ใส่เวลา:")
data=time.split(":")
h=int(data[0])
m=int(data[1])
h_degree= (h%12)*30 + m*0.5
m_degree= m*6
angle=abs(h_degree-m_degree)
angle_close=min(angle, 360-angle)
print("องศาเเคบระหว่างเข็มชั่วโมงและเข็มนาที:",angle_close,"องศา")
print("องศากว้างระหว่างเข็มชั่วโมงและเข็มนาที:",max(angle, 360-angle),"องศา")