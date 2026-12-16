I think after the catastrophe of problem 3, I was "anxious" over performance, and sat down and thought through the problem. In git you can see a slightly older version of part_1 that worked, and was much cleaner (using combinations instead of loops), but I optimized for performance.

This meant that `part_2.py` is identical to `part_1.py`, with no changes (other than the file parsing)-- and it works just as well. 

I wonder if combinations would have been performant enough, with much lesser code to read -- and have been far simpler. For comparison here is the difference between the two. Combinations "works" but we'll be comparing two segments that might have already "passed" with each other which doesn't add anything meaningful.

## After optimization (what's in the file)

```python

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

```

## Before Optimization

```python

def compare_segments(segments: list[str]) -> bool:

    for segment_1, segment_2 in combinations(segments, 2):
        for i in range(len(segment_1)):
            if segment_1[i] == "?" or segment_2[i] == "?":
                continue
            elif segment_1[i] != segment_2[i]:
                return False

    return True
```




