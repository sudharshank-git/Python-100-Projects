print("welcome to Type Checking and converting session")
a="Hello"
b=120
c=1.22
d=True
print(f"A type is {type(a)}\n B type is {type(b)}\n C type is {type(c)}\n D type is {type(d)}")



e=3*6+8/2-10
f=10

f+=10
print(f"F after +=10 is {f}")
f-=5
print(f"F after -=5 is {f}")
f*=2
print(f"F after *=2 is {f}")
f//=5
print(f"F after /=5 is {f}")
print("Priority order:\n()>>**>>*>>//>>/>>+>>-...\n"+str(e))