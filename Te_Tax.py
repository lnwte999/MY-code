s=float(input("Enter your salary: "))
Salary=s*12
net_salary=Salary
tax=0
range_tax=[0,5,10,15,20,25,30,35]
cancle_amount=[150000,300000,500000,750000,1000000,2000000,5000000]

if net_salary <= 150000:
    tax += 0
elif net_salary >= 150001 and net_salary <= 300000:
    tax += ((net_salary - cancle_amount[0])/100)*range_tax[1]
elif net_salary >= 300001 and net_salary <= 500000:
    tax = 7500
    tax += ((net_salary - cancle_amount[1])/100)*range_tax[2]
elif net_salary >= 500001 and net_salary <= 750000:
    tax = 7500+20000
    tax += ((net_salary - cancle_amount[2])/100)*range_tax[3]
elif net_salary >= 750001 and net_salary <= 1000000:
    tax = 7500+20000+37500
    tax += ((net_salary - cancle_amount[3])/100)*range_tax[4]
elif net_salary >= 1000001 and net_salary <= 2000000:
    tax = 7500+20000+37500+50000
    tax += ((net_salary - cancle_amount[4])/100)*range_tax[5]
print(tax)
