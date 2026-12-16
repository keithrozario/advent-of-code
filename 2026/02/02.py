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


def rearrange_waypoints(waypoints: str) -> str:
    unique_waypoints = set(list(waypoints))
    current_waypoint = "r"
    waypoint_order = []

    for _ in range(len(unique_waypoints)):
        next_waypoint = get_furthest_waypoint(current_waypoint, unique_waypoints)
        current_waypoint = next_waypoint
        waypoint_order.append(current_waypoint)
        unique_waypoints.remove(
            current_waypoint
        )  # otherwise we'll just loop through "r"s

    rearranged_waypoints = []
    for waypoint in waypoint_order:
        rearranged_waypoints.append(waypoint * (waypoints.count(waypoint)))

    return "".join(rearranged_waypoints)


def get_furthest_waypoint(current_waypoint: str, unique_waypoints: set[str]) -> str:
    line = ["r", "o", "y", "g", "b", "v"]
    current_waypoint_index = line.index(current_waypoint)

    for i in range(0, 6):
        if line[current_waypoint_index - i] in unique_waypoints:
            return line[current_waypoint_index - i]

    return ""


assert get_furthest_waypoint("r", set(list("ybyb"))) == "b"
assert get_furthest_waypoint("b", set(list("yy"))) == "y"
assert get_furthest_waypoint("r", set(list("rrbbyy"))) == "r"


assert rearrange_waypoints("rybryb") == "rrbbyy"
assert rearrange_waypoints("vrvbvg") == "rvvvbg"

assert calc_distance("obbvb") == 16
assert calc_distance("roygbv") == 11
assert calc_distance("vbgyor") == 30
assert calc_distance("vvvvvv") == 35

assert (calc_distance(rearrange_waypoints("vrvbvg"))) == 33
assert (calc_distance(rearrange_waypoints("groovyyoyo"))) == 55
assert (calc_distance(rearrange_waypoints("roygbvroygbvroygbv"))) == 103


with open("input.txt", "r") as input_file:
    waypoints = input_file.read().strip()

print(calc_distance(rearrange_waypoints(waypoints)))
