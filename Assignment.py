
# EXERCISE 1 - SOLUTIONS

# 1) Filter only negative and zero using list comprehension
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
filtered_numbers = [n for n in numbers if n <= 0]

print("Filtered numbers:", filtered_numbers)


# 2) Flatten list of lists of lists to one-dimensional list
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [num for sublist in list_of_lists for num in sublist]

print("Flattened list:", flattened_list)


# 3) Create list of tuples using list comprehension
power_tuples = [(n, 1, n, n**2, n**3, n**4, n**5) for n in range(11)]

print("List of power tuples:")
for item in power_tuples:
    print(item)


# 4) Flatten countries into formatted lists
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

flattened_countries = [
    [country.upper(), country[:3].upper(), city.upper()]
    for [(country, city)] in countries
]

print("Flattened countries:", flattened_countries)


# 5) Change list to list of dictionaries
countries_dict = [
    {'country': country.upper(), 'city': city.upper()}
    for [(country, city)] in countries
]

print("Countries as dictionaries:", countries_dict)


# 6) Concatenate names into full names
names = [
    [('Asabeneh', 'Yetayeh')],
    [('David', 'Smith')],
    [('Donald', 'Trump')],
    [('Bill', 'Gates')]
]

full_names = [f"{first} {last}" for [(first, last)] in names]

print("Full names:", full_names)
