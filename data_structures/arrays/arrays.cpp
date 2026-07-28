#include <array>
#include <print>
#include <vector>

// C++23 allows simple printing and other neat features
// We can use std::println in C++23 if supported, otherwise standard std::cout

int main() {
  std::println("--- Arrays in C++ ---");

  // C-style array
  int c_arr[5] = {1, 2, 3, 4, 5};

  // C++ std::array (fixed size)
  std::array<int, 5> cpp_arr = {1, 2, 3, 4, 5};

  // C++ std::vector (dynamic size array)
  std::vector<int> dynamic_arr = {1, 2, 3, 4, 5};

  return 0;
}
