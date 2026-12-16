a = float(input('Введите первое число: '))
b = float(input('Введите второе число: '))
oper = input("Выберите действие: +, -, *")
if oper == "+":
	print('Результат:', a+b)
elif oper == "-":
	print('Результат:', a-b)
elif oper == "*":
	print('Результат:', a*b)
elif operation == "/":
	print("Результат:", a / b)
else:
	print('Неизвестная операция')

