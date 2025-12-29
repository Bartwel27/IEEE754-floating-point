

def _bin(bin):
	power = 2
	count = 0
	str = bin
	
	notallowed = "23456789"
	
	rev = str[::-1]
	print(f"binary digits [ {str} ] ")
	
	decimal = 0
	print("\nbinary | weights")
	for i in range(count, len(str)):
		
		if str in notallowed:
			print("only 1s and 0s allowed")
			break
			
		count=+1
		print("  "+rev[i],"   |","  ",pow(power,i))
		
		if rev[i] == "1":
			decimal += pow(power,i)
	print(f"binary values of {decimal} for [ {str} ]\n")

myin = input("enter sequence of binary digits: ")
_bin(myin)
		