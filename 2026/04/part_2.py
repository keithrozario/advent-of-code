def create_segments(instruction: str, size: int) -> list[str]:
    """
    Segments an instruction into segments of <size>.
    Pads the last segment with "?"
    """
    segments = [instruction[i : i + size] for i in range(0, len(instruction), size)]
    segments[-1] = segments[-1].ljust(size, "?")

    return segments


def compare_segments(segments: list[str]) -> bool:

    master_segment = segments[0]

    for segment in segments[1:]:
        for i in range(len(segment)):
            if segment[i] == "?":
                pass
            elif master_segment[i] == "?":
                master_segment = (
                    master_segment[:i] + segment[i] + master_segment[i + 1 :]
                )
            elif master_segment[i] != segment[i]:
                return False

    return True


def get_smallest_segment(input: str) -> int:

    for segment_size in range(1, len(input)):
        segments = create_segments(input, segment_size)
        if compare_segments(segments):
            return segment_size

    return len(input)


def calc_total_from_file(input_file: str) -> int:
    with open(input_file, "r") as instruction_file:
        instructions = instruction_file.readlines()

    instruction_full = "".join([instruction.strip() for instruction in instructions])

    print(instruction_full)

    return get_smallest_segment(instruction_full)


sample = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

assert (create_segments(sample[0], 3)) == ["rgb", "rgb", "rgb", "r??"]
assert (create_segments(sample[0], 5)) == ["rgbrg", "brgbr"]
assert (create_segments(sample[0], 4)) == ["rgbr", "gbrg", "br??"]

assert compare_segments(["rgb", "rgb"])
assert compare_segments(["r?b", "rgb"])
assert compare_segments(["r?br", "rgb?"])
assert not compare_segments(["rrb", "rgb"])

assert get_smallest_segment(sample[0]) == 3
assert get_smallest_segment(sample[1]) == 2
assert get_smallest_segment(sample[2]) == 5

assert calc_total_from_file("sample2.txt") == 16
print(calc_total_from_file("input.txt"))
