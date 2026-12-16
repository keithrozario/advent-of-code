def calc_distance(waypoints: str) -> int:
    line = ["r", "o", "y", "g", "b", "v"]
    robot_relative_position = 0  # releative to the current roygbv set
    roygbv_sets = 0

    for waypoint in waypoints:
        waypoint_index = line.index(waypoint)
        if waypoint_index <= robot_relative_position:
            roygbv_sets += 1  # robot has to make one trip to the next set
        robot_relative_position = waypoint_index

    robot_absolute_position = 6 * roygbv_sets + robot_relative_position

    return robot_absolute_position


assert calc_distance("obbvb") == 16
assert calc_distance("roygbv") == 11
assert calc_distance("vbgyor") == 30
assert calc_distance("vvvvvv") == 35

print("Happy")

with open("input.txt", "r") as input_file:
    waypoints = input_file.read().strip()

print(calc_distance(waypoints=waypoints))
