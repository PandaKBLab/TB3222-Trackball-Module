if(CONFIG_PAW3222)
    zephyr_library()
    zephyr_library_sources(src/paw3222.c)
    zephyr_include_directories(include)
endif()

