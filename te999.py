loanAmount = 3000000
interestRate = 5
roundData = 120
yearStart = 2026
monthStart = 1

payOffer = 3.34
payPerMonth = round((loanAmount / roundData) + payOffer, 0)

def calDay(_month, _year):
    days = 0

    if (_month == 1 or
        _month == 3 or
        _month == 5 or
        _month == 7 or
        _month == 8 or
        _month == 10 or
        _month == 12):
        days = 31
    elif _month == 2:
        if _year % 4 == 0 or _year % 100 == 0:
            days = 29
        else:
            days = 28
    else:
        days = 30

    return days

def calDayofYear(_year):
    days = 0

    if _year % 4 == 0 or _year % 100 == 0:
        days = 366
    else:
        days = 365

    return days

sum_pay = 0
sum_interest = 0
sum_payPerMonth = 0

for i in range(120):

    dayData = calDay(monthStart, yearStart)

    interestPay = round((((loanAmount / 100) * interestRate)
                         / calDayofYear(yearStart)) * dayData, 2)
    
   

    if loanAmount < payPerMonth:
        principalPay = loanAmount
    else:
        principalPay = payPerMonth

    netPay = interestPay + principalPay
    netPay = round(netPay, 2)
    
    sum_pay = sum_pay + netPay
    sum_interest = sum_interest + interestPay
    
    
    sum_payPerMonth = sum_payPerMonth + principalPay

    
    print(i + 1, loanAmount, dayData,'/',monthStart,'/',yearStart,
          dayData, interestPay, principalPay, netPay)
    
    
    loanAmount = loanAmount - principalPay
    monthStart = monthStart + 1 
    if monthStart == 13:
        print('total', yearStart, round(sum_interest, 2), round(sum_payPerMonth, 2), round(sum_pay))
        monthStart = 1
        yearStart = yearStart + 1
        print(" ")
