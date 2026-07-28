#include <assert.h>
#include <stddef.h>

template <typename T>
class LinkedList {
 private:
  struct Node {
    T value;
    Node* next;

    Node(T value) : value(value), next(nullptr) {}
    Node(T value, Node* next) : value(value), next(next) {}
  };

  Node* head;
  size_t length;

 public:
  LinkedList() : head(nullptr), length(0) {}

  ~LinkedList() {
    Node* current = head;
    while (current) {
      Node* next = current->next;
      delete current;
      current = next;
    }
  }

  void add(T value) {
    Node* new_node = new Node(value);
    assert(new_node);
    new_node->next = head;
    head = new_node;
    length++;
  }

  void remove() noexcept {
    assert(head != nullptr);
    Node* old_head = head;
    head = head->next;
    delete old_head;
    length--;
  }

  bool contains(const T& value) const {
    Node* current = head;
    while (current) {
      if (current->value == value) return true;
      current = current->next;
    }
    return false;
  }

  const T& get_head_val() const noexcept {
    assert(head);
    return head->value;
  }

  /*
   * reverse()
   * ---------
   * Reverses the linked list in-place in O(n) time using three pointers.
   *
   * At each step, the algorithm keeps track of three consecutive nodes:
   *   - prev    : the node behind current (starts as nullptr)
   *   - current : the node being processed
   *   - next    : the node ahead of current (saved before redirecting)
   *
   * For each node, the forward link (current->next) is redirected to point
   * backwards at prev instead of forward at next. This effectively reverses
   * the chain one node at a time without any extra memory allocation.
   *
   * Visual example:
   *
   *   Before: head → [30|→] → [20|→] → [10|∅]
   *
   *   Step 1: prev=∅,  current=30, next=20  →  ∅ ← [30]   [20] → [10]
   *   Step 2: prev=30, current=20, next=10  →  ∅ ← [30] ← [20]   [10]
   *   Step 3: prev=20, current=10, next=∅   →  ∅ ← [30] ← [20] ← [10]
   *
   *   After:  head → [10|→] → [20|→] → [30|∅]
   *
   * When current reaches nullptr, prev is sitting at the new head.
   *
   * Time:  O(n) — single pass through the list
   * Space: O(1) — three pointers, no allocation
   */
  void reverse() {
    Node* prev = nullptr;
    Node* current = head;

    while (current) {
      Node* next = current->next;
      current->next = prev;
      prev = current;
      current = next;
    }

    head = prev;
  }
};

template <typename T>
class Stack {
 private:
  LinkedList<T> list;

 public:
  Stack(LinkedList<T> list) : list(list) {}
  ~Stack() {}

  void push(const T& value) { list.add(value); }

  void pop() {}

  const T& peek() {}

  bool is_empty() { return list.get_head_val() != nullptr; }

  size_t size() {}
};
