def main():
    try:
        first = float(input("Первое число: "))
        second = float(input("Второе число: "))
    except ValueError:
        print("Ошибка: введите число, например 2.5.")
        return

    print(f"Сумма: {first + second:g}")
    print(f"Разность: {first - second:g}")


if __name__ == "__main__":
    main()
