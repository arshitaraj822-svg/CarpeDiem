"""
Simple Interest = (P * R * T) / 100
P = Principle Amount
R = Rate of Interest
T = Time duration
"""

'''
p = float(input("Enter the Principle Amount: "))
r = float(input("Enter the Rate of Interest: "))
t = float(input("Enter the Time Duration: "))
si = (p * r * t) / 100
print("Simple Interest: ", si)
'''


"""
Compound Interest

Amount = p( 1 + (r / 100)) ** t
ci = Amount -p
"""
p = float(input("Enter the Principle Amount: "))
r = float(input("Enter the Rate of Interest: "))
t = float(input("Enter the Time Duration: "))
amount1 = p * ( 1 + (r / 100)) ** t
amount2 = p * pow(( 1 + (r / 100)),t)
print("Compound Interest: ", round(amount1,2) - p)
print("Compound Interest: ", round(amount2,2) - p)