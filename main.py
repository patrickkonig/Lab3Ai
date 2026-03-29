
#1

while True:
    print("\n Joc Nou")
    j1 = input("Jucător 1 (piatra, hartie, foarfeca): ").lower()
    j2 = input("Jucător 2 (piatra, hartie, foarfeca): ").lower()

    if j1 == j2:
        print("Este egalitate!")
    elif (j1 == "piatra" and j2 == "foarfeca") or \
         (j1 == "foarfeca" and j2 == "hartie") or \
         (j1 == "hartie" and j2 == "piatra"):
        print("Felicitări Jucător 1! Ai castigat!")
    else:
        print("Felicitări Jucător 2! Ai castigat!")

    nou = input("Jucați din nou? (da/nu): ").lower()
    if nou != "da":
        print("La revedere!")
        break

#2
def genereaza_factura(nume_client, **produse):
    print(f"--- Factură pentru: {nume_client} ---")

    total = 0
    for produs, pret in produse.items():
        print(f"- {produs}: {pret} RON")
        total += pret

    print("---------------------------------")
    print(f"Total de plata: {total} RON\n")

genereaza_factura("Alexandru", suc=8, oua=10, tort=50)

#3
def normalize_data(data):
    min_val = min(data)
    max_val = max(data)
    return [(x - min_val) / (max_val - min_val) for x in data]

data = [10, 20, 30, 40, 50]
print(normalize_data(data))

#4
my_list = [1, 2, 3]
squared_list = list(map(lambda x: x**2, my_list))
print(squared_list)

#5
a = [(0, 2), (4, 3), (9, 9), (10, -1)]
sorted_a = sorted(a, key=lambda x: x[1])
print(sorted_a)

#6
orig_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_list = list(filter(lambda x: x % 2 == 0, orig_list))
odd_list = list(filter(lambda x: x % 2 != 0, orig_list))
print(even_list)
print(odd_list)

#7
prices = [100, None, 200, 50, None, 300]
cleaned_prices = list(map(lambda x: x * 0.9, filter(lambda x: x is not None, prices)))
print(cleaned_prices)

#8
import datetime
dt = datetime.datetime(2023, 4, 24, 9, 3, 32, 744178)

year = (lambda d: d.year)(dt)
month = (lambda d: f"{d.month:02}")(dt)
day = (lambda d: f"{d.day:02}")(dt)
time = (lambda d: d.strftime("%H:%M:%S.%f"))(dt)

print(year)
print(month)
print(day)
print(time)

#9
def sum_lists(l1, l2):
    return [x + y for x, y in zip(l1, l2)]

list1 = [1, 2, 3, 4, 5]
list2 = [10, 20, 30, 40, 50]
print(sum_lists(list1, list2))

#10
even_0_100 = [x for x in range(101) if x % 2 == 0]
cubes_10 = [x**3 for x in range(1, 11)]
common_elements = [x for x in [1, 2, 3, 4] if x in [3, 4, 5, 6]]

print(even_0_100)
print(cubes_10)
print(common_elements)

#11
even_0_100 = [x for x in range(101) if x % 2 == 0]
cubes_10 = [x**3 for x in range(1, 11)]
common_elements = [x for x in [1, 2, 3, 4] if x in [3, 4, 5, 6]]

print(even_0_100)
print(cubes_10)
print(common_elements)

#12
squares_dict = {x: x**2 for x in range(1, 11)}
char_count = {char: "abracadabra".count(char) for char in "abracadabra"}
divisors_dict = {x: [d for d in range(1, x + 1) if x % d == 0] for x in range(1, 11)}

print(squares_dict)
print(char_count)
print(divisors_dict)



