# LeetCode & Data Structures

DSA practice — Python for LeetCode problems, C++ for data structure
implementations from scratch.

## Structure

```
├── 1_two_sum.py               # LeetCode 1 — Two Sum (Python)
├── 2_add_two_numbers.py        # LeetCode 2 — Add Two Numbers (Python)
├── data_structures/            # C++ implementations
│   ├── arrays/
│   ├── linked_lists/
│   ├── stacks/
│   ├── queues/
│   └── hashmaps/
├── random_programs/            # Quick C++ sketches
├── learnings/                  # Notes on concepts
├── CMakeLists.txt              # Build config (C++23)
└── build/                      # CMake output (gitignored)
```

## Why Python for LeetCode?

Python lets me focus on the algorithm, not the compiler. No memory management,
no type boilerplate — just the core logic. Solutions are annotated with
time/space complexity and tested with built-in `unittest`.

Run a solution:

```nu
uv run 1_two_sum.py
```

Run all tests:

```nu
for $file in (glob *.py) { uv run $file }
```

## C++ Data Structures

Built from scratch under `data_structures/` to understand memory layout,
pointer semantics, and the Rule of Five. Configured with CMake + C++23.

Build:

```sh
cmake -S . -B build
cmake --build build
```
