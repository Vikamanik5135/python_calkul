try:

    m = int(input("Выберете нужную программу: 0 - калькулятор, 1 - сравнение чисел, 2 - побитовые функции"))

    if m != 0 and m != 1 and m != 2:
        print("Выберите из предложенного")
    else: 

        if m == 0:
            c1 = ["+", "-", "*", "/", "//", "%", "**"]
            c = input("Введите знак из предложенных: +, -, *, /, //, %, **")
            if c not in c1:
                print("Введите знак из предложенных")
            elif c in c1:
                a = int(input("Введите первое число"))
                b = int(input("Введите второе число"))
                if c is "+":
                    print(a + b)
                else:
                    if c is "-":
                        print(a - b)
                    elif c is not "-":
                        if c is "*":
                            print(a * b)
                        else:
                            if c is "/":
                                if a > b:
                                    print(a / b)
                                else:
                                    print(b / a)
                            else:
                                if c is "//":
                                    if a > b:
                                        print(a // b)
                                    else:
                                        print(b // a)
                                else:
                                    if c is "%":
                                        if a > b:
                                            print(a % b)
                                        else:
                                            print(b % a)
                                    else:
                                        if c is "**":
                                            print(a ** b)

        elif m == 1:
            a = int(input("Введите первое число"))
            b = int(input("Введите второе число"))
            if a is b: 
                print("Первое число равно второму")
            if a is not b:
                print("Первое число не равно второму")

            if a > b:
                print("Первое число больше чем второе")
            if a < b:
                print("Второе число мень чем первое")

            if a >= b: 
                if a == b:
                    print("Чсила равны")

            if a >= b: 
                if a != b:
                    print("Первое число Больше второго")

            if a <= b: 
                if a == b:
                    print("Числа равны")

            if a <= b: 
                if a != b:
                    print("Иторое число больше чем второе")

        elif m == 2:
            d = input("Введите из предложенного знак: &, |, ^, ~, <<, >>")
            if d != "&" and d != "|" and d != "^" and d != "~" and d != "<<" and d != ">>":
                print("Введите знак из предложенных")
            elif d == "&" or d == "|" or d != "^" or d == "~" or d == "<<" or d == ">>":
                if d == "&":
                    a = int(input("Введите первое число"))
                    b = int(input("Введите второе число"))
                    print(a & b)

                if d == "|" :
                    a = int(input("Введите первое число"))
                    b = int(input("Введите второе число"))
                    print(a | b)

                if d == "^" :
                    a = int(input("Введите первое число"))
                    b = int(input("Введите второе число"))
                    print(a ^ b)

                if d == "~":
                    a = int(input("Введите число"))
                    print(~a)

                if d == "<<":
                    a = int(input("Введите число"))
                    print(a << 1)

                if d == ">>":
                    a = int(input("Введите число"))
                    print(a >> 1)
except: 
    print("Ошибкка")




