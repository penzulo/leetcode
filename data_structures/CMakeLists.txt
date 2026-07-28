# CMakeLists.txt for data structures

# Add executables for each data structure practice
add_executable(ds_arrays arrays/arrays.cpp)
add_executable(ds_linked_lists linked_lists/linked_lists.cpp)
add_executable(ds_hashmaps hashmaps/hashmaps.cpp)
add_executable(ds_stacks stacks/stacks.cpp)
add_executable(ds_queues queues/queues.cpp)

# Enable C++23 explicitly for these targets (optional since it is set globally, but good practice)
target_compile_features(ds_arrays PRIVATE cxx_std_23)
target_compile_features(ds_linked_lists PRIVATE cxx_std_23)
target_compile_features(ds_hashmaps PRIVATE cxx_std_23)
target_compile_features(ds_stacks PRIVATE cxx_std_23)
target_compile_features(ds_queues PRIVATE cxx_std_23)
