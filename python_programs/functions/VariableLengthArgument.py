#Variable Length Arguments

#Example 1
def add(x, y):
	c = x+y
	print("Addition:", c)
	
add(34, 28)

#Example 2
def add(*num):
	e = num[0]+num[1]+num[2]
	print("Addition:", e)
	
add(5, 20, 41)

#Example 3
def add(x, *num):
	z = x+num[0]+num[1]
	print("Addition:", z)
	
add(75, 12, 14)