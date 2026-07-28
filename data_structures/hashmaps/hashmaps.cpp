#include <iostream>
#include <unordered_map>
#include <string>

int main() {
    std::cout << "--- Hashmaps in C++ ---" << std::endl;
    
    // C++ standard hashmap is std::unordered_map
    std::unordered_map<std::string, int> map;
    
    map["apple"] = 1;
    map["banana"] = 2;
    
    // To implement one from scratch, you'd need an array of linked lists (for chaining)
    // or an array with open addressing.
    
    return 0;
}
