def binary_search(number_list, x):
    start = 0
    end = len(number_list) - 1
    while start <= end:
        center = start + (end - start) // 2 # Dzielenie przez z zaokrągleniem w dół (math.floor)
        if number_list[center] == x:
            return center
        elif number_list[center] < x:
            start = center + 1
        else:
            end = center - 1
    return -1


numbers_list = [3, 4, 7, 9, 11, 15, 18, 23, 31, 69]
searched_number = input("Wprowadź liczbę: ").strip()
try:
    searched_number = int(searched_number)
except ValueError:
    print("Nie wprowadziłeś liczby!")
    exit(1)
index = binary_search(numbers_list, searched_number)
if index == -1:
    print("Nie ma takiej liczby w liście")
else:
    print(f"Znaleziono liczbę {3} na indeksie {index}")
