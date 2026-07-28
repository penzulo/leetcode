#include <iostream>
#include <stack>
#include <vector>

// Implementing a basic stack from scratch using a dynamic array (std::vector)
template <typename T>
class Stack {
private:
    std::vector<T> elements;
public:
    void push(T const& elem) {
        elements.push_back(elem);
    }
    
    void pop() {
        if (!elements.empty()) {
            elements.pop_back();
        }
    }
    
    T top() const {
        return elements.back();
    }
    
    bool empty() const {
        return elements.empty();
    }
};

int main() {
    std::cout << "--- Stacks in C++ ---" << std::endl;
    
    Stack<int> myStack;
    myStack.push(10);
    myStack.push(20);
    
    return 0;
}
