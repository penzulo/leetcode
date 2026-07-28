cmake_minimum_required(VERSION 3.20)
project(LeetCodeAndDS CXX)

# Require C++23
set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Export compile_commands.json for clangd
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# We can keep binaries separate by letting CMake build in a 'build' directory.
# CMake will put output binaries here:
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

# Subdirectories for your projects
add_subdirectory(data_structures)
# add_subdirectory(random_programs) # You can uncomment this and add a CMakeLists.txt there later
