def binary_search(number_list, x):
    search_space_start = 0
    search_space_end = len(number_list) - 1
    while search_space_start <= search_space_end:
        search_space_center = search_space_start + (search_space_end - search_space_start) // 2 # Dzielenie przez z zaokrągleniem w dół (math.floor)
        if number_list[search_space_center] == x:
            return search_space_center
        elif number_list[search_space_center] < x:
            search_space_start = search_space_center + 1
        else:
            search_space_end = search_space_center - 1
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
    print(f"Znaleziono liczbę {searched_number} na indeksie {index}")
