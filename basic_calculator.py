import sys
print('Greetings'.center(20,'-'))
ask1, ask2 = 0,0
while True:
	try:
		ask1 = int(input("Enter your 1st number: "))
	except Exception as e:
		print("Error {0}: Please enter a valid integer for the first number.".format(e))
		continue
	try:
		ask2 = int(input("Enter your 2nd number: "))
	except Exception as e:
		continue
	symbol = input("Please enter any of the four symbols i.e + - / * or e(exit): ")
	if symbol is '+':
		print("Answer of the given numbers is: "+ str(ask1  + ask2))
	elif symbol is '-':
		print("Answer of the given numbers is: "+ str(ask1 - ask2))
	elif symbol is '/':
		if ask2 == 0:
			print("Division by zero is not allowed.")
		else:
			print("Answer of the given numbers is: "+ str(ask1 // ask2))
	elif symbol is '*':
		print("Answer of the given numbers is: "+ str(ask1 * ask2))
	elif symbol is 'e':
		break
	else:
		print("Invalid symbol. Please enter one of +, -, /, *.")
		continue
	symbol = input("Do you want to continue? (yes/no): ")
	if symbol.lower() != 'yes':
		break
	
