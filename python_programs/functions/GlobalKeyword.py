# Global Keyword
#Example 1
a = 50
def show():
	a = 10
	print("A:",a)		
show()
print("A:",a)			

#Example 2
a = 50
def show():
	global a			
	print("A:",a)
	a = 20				
	print("A:",a)
show()
print("A:",a)			