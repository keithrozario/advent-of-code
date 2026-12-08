## 2025-03-20 - [Redundant iteration overhead in python list operations]
**Learning:** O(n) python functions like `list.index()` and iterator generators like `itertools.groupby()` can silently cause massive performance bottlenecks (O(n^2) or worse) when called repeatedly within a loop, especially on large lists (e.g. 100k+ elements).
**Action:** Always consider maintaining explicit state (like tracking the current index or creating a dictionary/list of locations) instead of repeatedly scanning a list from the beginning.
