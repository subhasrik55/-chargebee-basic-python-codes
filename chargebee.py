#variables = values
a=5
b=1.1
c="chargebee"
d=4+2j
e=True
print(a,b,c,d,e)
print(type(a),type(b),type(c),type(d),type(e))


#list,tuple,set,dict
a="subhasri"
print(a[1])
#print(a[startindex,stopindex-1])
print(a[4:])
print(a[3:5])
print(a[:])
print(a[::2])
print(a[::-1])
print(a[4::6])
print(a[::])
print(a[::-1])

b="     jeyasri  "
print(b.strip())
print(b.lstrip())
print(b.rstrip())

c="jeyasri"
print(c[::-1])



a=["kishore","subha","saravanan","jeya"]
print(a)
print(type(a))

v=("kishore","subha","saravanan","jeya")
print(v)
print(type(v))

d={1,2,3,4}
print(d)
print(type(d))

e={1:"kish",2:"subi",3:"jei",4:"sarav"}
print(e)
print(type(e))
print(e[1])

f={"veg":{"tomato":5,"chilli":6},"fruits":{'apple':5,'mango':5,'litchi':10}}
print((f))
print(f["fruits"])
