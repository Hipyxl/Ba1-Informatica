cmake_minimum_required(VERSION 3.20)
project(ProgrammerenInC C)

set(CMAKE_C_STANDARD 17)

# elk .c-bestand in deze map wordt een apart programma
file(GLOB SOURCES CONFIGURE_DEPENDS "${CMAKE_SOURCE_DIR}/*.c")
foreach(src ${SOURCES})
    get_filename_component(name ${src} NAME_WE)
    add_executable(${name} ${src}
            les_3/oef_4_3_2.c
            les_3/oef_4_3_2.c
            les_3/oef_4_3_2.c)
endforeach()