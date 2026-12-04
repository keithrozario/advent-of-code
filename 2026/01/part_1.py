with open("input.txt", "r") as input_file:
    ids = input_file.readlines()

ids_int = [int(id) for id in ids]

id_count = {}

for id in ids_int:
    try:
        id_count[id] += 1
    except KeyError:
        id_count[id] = 1

sorted_id_count = dict(sorted(id_count.items(), key=lambda item: item[1], reverse=True))
first_three_keys = list(sorted_id_count)[:3]

total = 1
for key in first_three_keys:
    total = total * key

print(total)

