a=int(input("Enter a number:"))
if not False:
    print("not integer")
if a % 2 == 0:
    print(f"{a} is an even number")
    a+=int(input("enter number to add:"))
    if a % 2 != 0 and a<10:
        print(f"now {a} is an odd under 10 ")
    elif a % 2 != 0 and a>10:
        print(f"{a} is an odd above 10")
    elif a % 2 == 0 and a>10:
        print(f"{a} is an even number")
    else:
        print(f"{a} is an odd number")
else:
    print(f"{a} is an odd number")