def plus_two(number):
    try:
        result=2+number
        print(f"{result}")
    except TypeError:
        print("Введите число!")

plus_two(10)
plus_two("десять")



def getindex():
    my_list=[10, 20, 30, 40, 50]
    print(f"Список: {my_list} (доступные индексы от 0 до 4)")

    try:
        index=int(input("Введите индекс элемента: "))

        element=my_list[index]
        print(f"Элемент под индексом {index} равен {element}")

    except IndexError:
        print("Ошибка: Индекс выходит за границы списка!")
    except ValueError:
        print("Ошибка: Нужно ввести целое число!")

getindex()




def check_chess_move():
    print("Выберите фигуру:")
    print("1. Ладья")
    print("2. Король")
    print("3. Ферзь (Дама)")
    print("4. Конь")

    try:
        choice=input("Введите номер фигуры (1-4): ").strip()
        if choice not in ['1', '2', '3', '4']:
            print("Ошибка: Выберите число от 1 до 4.")
            return

        coords=input("Введите координаты x1 y1 x2 y2 (через пробел, от 1 до 8): ").split()

        if len(coords)!=4:
            raise ValueError("Нужно ввести ровно 4 числа (x1, y1, x2, y2).")

        x1, y1, x2, y2=map(int, coords)

        if not all(1<=i<=8 for i in [x1, y1, x2, y2]):
            print("Ошибка: Координаты должны быть в диапазоне от 1 до 8.")
            return

        if x1==x2 and y1==y2:
            print("Фигура уже стоит на этой клетке!")
            return

        result=False

        if choice=='1':
            result=(x1==x2 or y1==y2)

        elif choice=='2':
            result=(abs(x1-x2)<=1 and abs(y1-y2)<=1)

        elif choice=='3':
            result=(x1==x2 or y1==y2) or (abs(x1-x2)==abs(y1-y2))

        elif choice=='4':
            dx=abs(x1-x2)
            dy=abs(y1-y2)
            result=(dx==2 and dy==1) or (dx==1 and dy==2)

        if result:
            print("YES (Ход возможен)")
        else:
            print("NO (Ход невозможен)")

    except ValueError as e:
        print(f"Ошибка ввода: {e}. Пожалуйста, вводите только целые числа.")
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")


if __name__ == "__main__":
    check_chess_move()