#include <iostream>
#include <queue>

// Implementing a basic queue using an array or a linked list
template <typename T>
class Queue {
    // Left as an exercise to implement using Node structure or std::deque
};

int main() {
    std::cout << "--- Queues in C++ ---" << std::endl;
    
    std::queue<int> stdQueue;
    stdQueue.push(1);
    stdQueue.push(2);
    
    return 0;
}
