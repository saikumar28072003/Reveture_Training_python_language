a=[2,3.5,56,True,"sai",3]
print(type(a))
print(a[-3])
print(a[5])
print(a[0:5:2])

a.append(18)
print(a)
a.extend([28,"kumar",False])
print(a)
a.remove(3.5)
print(a)

a.pop(8)
print(a)
print(a.index(3))
a.insert(1,False)
print(a)