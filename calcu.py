choice = input("enter your choice(a \ b \ c \ d):\n    a.Add\n    b.subtract\n    c.Multiply\n    d.Divide \n =>  ")
def add(p, q):
    return p + q
def sub(p, q):
    return p - q
def mult(p, q):
    return p * q
def div(p, q):
    return p/q

t1 = int(input("Enter the first number:     "))
t2 = int(input("enter the second number:    "))

if choice == 'a':
    print(f"t1 + t2 = {add(t1, t2)}")
elif choice == 'b':
    print(f"t1 - t2 = {sub(t1, t2)}")
elif choice == 'c':
    print(f"t1 * t2 = {mult(t1, t2)}")
elif choice == 'd':
    print(f"t1 / t2 = {div(t1, t2)}")