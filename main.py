a=input()
b=input()
try:
    result=float(a)+float(b)
    print(result)
except ValueError:
    print(a+b)



data=input()
try:
    num=int(data)
    if not (100<=abs(num)<=999):
        print("Error")
    else:
        s_num=str(abs(num))
        d1, d2, d3=int(s_num[0]), int(s_num[1]), int(s_num[2])
        print(d1+d2+d3)
        print(d1*d2*d3)
except ValueError:
    print("Error")
except ZeroDivisionError:
    print("Error")


try:
    coords=input("Шахматы").split()
    if len(coords)!=4:
        raise ValueError

    x1, y1, x2, y2=map(int, coords)
    if not all(1<=i<=8 for i in [x1, y1, x2, y2]):
        print("Coordinates beetween 1-8")
    else:
        if (x1+y1)%2==(x2+y2)%2:
            print("Yes")
        else:
            print("No")

        if x1==x2 or y1==y2:
            print("Yes")
        else:
            print("No")
except(ValueError, IndexError):
    print("Error")

def check_chess():
    try:
        choice=input("1-Ладья, 2-король")
        data=input('координаты').split()
        x1, y1, x2, y2=map(int, data)
        if not all(1<=i<=8 for i in [x1, y1, x2, y2]):
            print("Coordinates beetween 1-8")
            return
        if choice=='1':
            if x1==x2 or y1==y2:
                print('Yes')
            else:
                print('No')
        if choice=='2':
            if abs(x1-x2)<=1 and abs(y1-y2)<=1:
                print('Yes')
            else:
                print('No')
        else:
            print('Error')
    except Exception:
        print(f"Error: {Exception}")
check_chess()


def avg(a, b):
    res=a*b
    if res<0:
        raise ValueError('Корень из отрицательного числа')
    return res ** 0.5
try:
    a=float(input())
    b=float(input())
    c=avg(a, b)

    print(format(c))
except ValueError:
    print(f"ошибка {ValueError}")
except TypeError:
    print(f"ошибка {TypeError}")
except Exception:
    print(f"ошибка {Exception}")



class NameTooLongError(Exception):
    pass


def check_name(name: str):
    if not isinstance(name, str):
        raise TypeError("Имя должно быть строкой")

    if len(name) > 4:
        raise NameTooLongError("Имя не должно содержать более 4 символов")

    return "Имя принято"

try:
    print(check_name("Иван"))
    print(check_name("Алексей"))
except NameTooLongError as e:
    print(f"Ошибка: {e}")
except TypeError as e:
    print(f"Ошибка типа: {e}")



class DepositError(Exception):
    pass
class InvalidValueError(DepositError):
    pass

def validate_values(amount, rate, period):
    if amount <= 0 or rate <= 0 or period <= 0:
        raise InvalidValueError("Все значения должны быть больше нуля")

def urgent_deposit(amount, rate, period):
    validate_values(amount, rate, period)
    profit=amount*rate*period/100
    return amount+profit

def bonus_deposit(amount, rate, period, bonus_percent=5, min_amount=100_000):
    validate_values(amount, rate, period)
    profit=amount*rate*period/100

    if amount>=min_amount:
        bonus=profit*bonus_percent/100
        profit+=bonus

    return amount+profit

def capitalization_deposit(amount, rate, period):
    validate_values(amount, rate, period)
    final_amount=amount*(1+rate/100)**period
    return final_amount

try:
    amount=float(input("сумма вклада: "))
    rate=float(input("процентная ставка: "))
    period=int(input("срок (лет): "))

    print("\nРезультаты:")
    print("Срочный вклад:", urgent_deposit(amount, rate, period))
    print("Бонусный вклад:", bonus_deposit(amount, rate, period))
    print("С капитализацией:", capitalization_deposit(amount, rate, period))

except ValueError:
    print("Ошибка: введены некорректные данные (не число)")
except InvalidValueError as e:
    print(f"Ошибка данных: {e}")
except ZeroDivisionError:
    print("Ошибка: деление на ноль")
except DepositError as e:
    print(f"Ошибка вклада: {e}")
except Exception as e:
    print(f"Неизвестная ошибка: {e}")
