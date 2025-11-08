hrs = input("Enter Hours:")
pay_rate = input("Enter rate:")

h = float(hrs)
r = float(pay_rate)

if h > 40:
    regular = 40 * r
    overtime = (h - 40) * (r * 1.5)
    payment = regular + overtime
    
else: 
    payment = h * r
    
print(payment)