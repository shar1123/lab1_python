# Ввод числа
num_input = input("Введите десятичное число: ")

# Проверяем, что введено число
if not num_input.isdigit():
    print("Ошибка: нужно ввести целое положительное число!")
else:
    #Строку в число
    number = int(num_input)

    # Ввод системы счисления
    base_input = input("Введите систему счисления (от 2 до 9): ")

    # Проверяем, что основание — число
    if not base_input.isdigit():
        print("Ошибка: основание должно быть числом!")
    else:
        base = int(base_input)

        # Проверяем диапазон системы счисления
        if base < 2 or base > 9:
            print("Ошибка: система счисления должна быть от 2 до 9!")
        else:
            # Если число равно 0
            if number == 0:
                result = "0"
            else:
                result = ""

                # Основной алгоритм перевода
                while number > 0:
                    ost = number % base  # остаток от деления
                    result = str(ost) + result  # добавляем в начало строки
                    number = number // base  # делим на основание

            # Вывод результата
            print("Результат перевода:", result)