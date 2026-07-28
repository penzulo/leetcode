#include <cassert>
#include <cstring>
#include <optional>

/*
 * Array<T>
 * --------
 * A simplified educational implementation inspired by std::vector.
 * Demonstrates templates, dynamic memory, RAII, const correctness, and operator
 * overloading.
 */
template <typename T>
class Array {
 private:
  // Pointer to heap-allocated storage. Owned by this class.
  T* data;

  // Number of elements currently stored.
  size_t length;

  // Maximum number of elements before reallocation is needed.
  size_t capacity;

  void grow() {
    const size_t new_capacity = (capacity == 0) ? 1 : capacity * 2;
    T* data_new = new T[new_capacity];
    memcpy(data_new, data, length * sizeof(T));
    delete[] data;
    data = data_new;  // NOTE: data_new is a stack variable which goes out of
                      // scope when function ends
    capacity = new_capacity;
  }

  void _swap(T& a, T& b) {
    T temp = a;
    a = b;
    b = temp;
  }

 public:
  // Creates an empty array using member initializer lists.
  Array() : data(nullptr), length(0), capacity(0) {}

  // Allocates storage for 'capacity' elements. 'explicit' prevents implicit
  // conversions.
  explicit Array(size_t capacity)
      : data(new T[capacity]), length(0), capacity(capacity) {}

  /*
   * Copy-From-Raw-Memory Constructor
   * Creates an Array from an existing C-style array using memcpy.
   * Note: This is only safe for trivially-copyable types.
   */
  explicit Array(const T* const source, const size_t capacity)
      : data(new T[capacity]), length(capacity), capacity(capacity) {
    memcpy(data, source, length * sizeof(T));
  }

  Array(const Array& other)
      : data(new T[other.capacity]),
        length(other.length),
        capacity(other.capacity) {
    memcpy(data, other.data, other.length * sizeof(T));
  }

  /*
   * Move Constructor
   * Steals values and data from pre-existing Array
   * Nullifies the pre-existing array
   * Is a O(1) operation
   */
  Array(Array&& other) noexcept
      : data(other.data), length(other.length), capacity(other.capacity) {
    other.data = nullptr;
    other.capacity = 0;
    other.length = 0;
  }

  /*
   * Move assignment operator
   * Functions like the move constructor
   * Used for convenience and has a security check
   * of moving same data over itself
   * NOTE: `&&` signifies an rvalue transfer
   */
  Array& operator=(Array&& other) noexcept {
    if (this == &other) return *this;

    delete[] data;

    data = other.data;
    length = other.length;
    capacity = other.capacity;

    other.data = nullptr;
    other.length = 0;
    other.capacity = 0;

    return *this;
  }

  /*
   * Copy assignment operator
   * Functions like the copy constructor but copies from an
   * existing Array object instead of a C-style array
   * NOTE: `&` signifies an lvalue copy
   */
  Array& operator=(const Array& other) noexcept {
    if (this == &other) return *this;

    delete[] data;

    data = new T[other.capacity];
    length = other.length;
    capacity = other.capacity;

    memcpy(data, other.data, other.capacity * sizeof(T));

    return *this;
  }

  // Releases heap memory owned by this object.
  ~Array() {
    delete[] data;
    data = nullptr;
  }

  /*
   * Safe Getter
   * Returns std::optional to handle out-of-bounds without exceptions or
   * sentinel values.
   */
  std::optional<T> get(const size_t index) const {
    if (index < length) {
      return data[index];
    }
    return std::nullopt;
  }

  // Const Subscript Operator for read-only access.
  const T& operator[](const size_t index) const {
    assert(index < length);
    return data[index];
  }

  // Mutable Subscript Operator for read/write access.
  T& operator[](const size_t index) {
    assert(index < length);
    return data[index];
  }

  void append(const T& value) {
    if (length == capacity) grow();
    data[length] = value;
    length++;
  }

  void insert_at_index(const size_t index, const T& value) {
    assert(index <= length);
    if (length == capacity) grow();
    memmove(&data[index + 1], &data[index], (length - index) * sizeof(T));
    data[index] = value;
    length++;
  }

  void delete_at_index(const size_t index) {
    assert(index < length);
    memmove(&data[index], &data[index + 1], (length - index - 1) * sizeof(T));
    length--;
  }

  void reverse() {
    if (length <= 1) return;

    T* left = data;
    T* right = &data[length - 1];

    while (left < right) {
      _swap(*left, *right);
      left++;
      right--;
    }
  }

  T pop() noexcept {
    T last = data[length - 1];
    length--;
    return last;
  }

  void clear() noexcept { length = 0; }

  size_t size() noexcept { return length; }

  T* data_ptr() const { return data; }

  bool is_empty() { return length == 0; }
};
