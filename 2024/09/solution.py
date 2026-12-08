from collections import Counter
import os

def find_free_space(free_spaces, file_size, max_index):
    """Finds the first free space block large enough for the file_size before max_index."""
    for i, space in enumerate(free_spaces):
        start_idx, length = space
        if start_idx >= max_index:
            return -1, -1
        if length >= file_size:
            return start_idx, i
    return -1, -1

def gen_physical_map(disk_map: str):
    """
    returns a list of the physical representation, where every block corresponds to one element on the list
    a free space is represented by a '.' in the element location
    a file is represented by the the FILE_ID in the element location    
    """
    
    physical_map = []
    for i, num in enumerate(disk_map):
        num = int(num)
        if i % 2 == 0: # file
            for _ in range(num):
                physical_map.append(str(int(i/2)))
        else: # free space
            physical_map.extend(['.'] * num)
    
    return physical_map

def find_first_free_block(physical_map, start_free, start_file):
    # ⚡ Bolt optimization: continue search from last known index
    try:
        first_free = physical_map.index('.', start_free)
    except ValueError:
        first_free = len(physical_map)

    last_file_location = start_file
    while last_file_location > -1 and physical_map[last_file_location] == '.':
        last_file_location -= 1

    return first_free, last_file_location

def swap_positions(last_file, first_free, physical_map):
    """
    swap positions of last_file and first_free in list
    """
    temp = physical_map[last_file]
    physical_map[last_file] = physical_map[first_free]
    physical_map[first_free] = temp
    return physical_map


base_path = os.path.dirname(os.path.abspath(__file__))

## Read in input txt
with open(os.path.join(base_path, "input.txt"), "r") as input:
    disk_map = input.read().strip()
physical_map = gen_physical_map(disk_map=disk_map)

# Re-arrange
# ⚡ Bolt optimization: avoid O(N^2) search overhead by passing start indices
first_free = 0
last_file_location = len(physical_map) - 1

while True:
    first_free, last_file_location = find_first_free_block(physical_map, first_free, last_file_location)
    if first_free > last_file_location:
        break
    else:
        physical_map = swap_positions(last_file_location, first_free, physical_map)
        first_free += 1
        last_file_location -= 1

# Calculate checksum
checksum = 0
for i, num in enumerate(physical_map):
    if num == '.':
        break
    else:
        checksum += i * int(num)

print(f"Checksum for part 1: {checksum}")

# Part two

## Read in input txt
with open(os.path.join(base_path, "input.txt"), "r") as input:
    disk_map = input.read().strip()

physical_map = gen_physical_map(disk_map=disk_map)
file_sizes = Counter(physical_map)

curr_file_id = int(list(file_sizes.keys())[-1])

# ⚡ Bolt optimization: explicit tracking of free spaces and files
# rather than rescanning the map every time reduces the process from O(N^2) to O(N).
free_spaces = []
file_locations = {}
curr_idx = 0
for i, num_str in enumerate(disk_map):
    num = int(num_str)
    if i % 2 == 0:
        fid = i // 2
        file_locations[fid] = curr_idx
    else:
        if num > 0:
            free_spaces.append((curr_idx, num))
    curr_idx += num

while True:
    curr_file_location = file_locations[curr_file_id]
    file_size = file_sizes[str(curr_file_id)]

    first_block, free_space_idx = find_free_space(free_spaces, file_size, curr_file_location)

    if first_block > -1:
        # Update physical map
        for i in range(file_size):
            physical_map[curr_file_location + i] = '.'
            physical_map[first_block + i] = str(curr_file_id)

        # Update free_spaces
        start_idx, length = free_spaces[free_space_idx]
        if length == file_size:
            free_spaces.pop(free_space_idx)
        else:
            free_spaces[free_space_idx] = (start_idx + file_size, length - file_size)

    curr_file_id -= 1 
    if curr_file_id == 1:
        break

checksum = 0
for i, num in enumerate(physical_map):
    if num != '.':
        checksum += i * int(num)
print(f"Checksum for part 2: {checksum}")
