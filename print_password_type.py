p  = input("Enter your password: ")
d= 0
u = 0
for ch in p:
    if ch >= '0' and ch <= '9':
        d = d + 1
    if ch >= 'A' and ch <= 'Z':
        u = u + 1
if len(p) < 6:
    print("Weak")
elif len(p) <= 10 and d >= 1:
    print("Medium")
elif len(p) > 10 and d >= 1 and u >= 1:
    print("Strong")
else:
    print("Invalid")
