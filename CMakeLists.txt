cmake_minimum_required(VERSION 3.5)
project(lookie_description)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY urdf launch rviz config
  DESTINATION share/${PROJECT_NAME}
)

# Optional build-time generators. Every package in the robot_description_generators
# group (ament resource and extension point of that name) is run here; none is named
# in this package.
ament_index_get_resources(_generators "robot_description_generators")
foreach(_generator IN LISTS _generators)
  find_package(${_generator} REQUIRED)
endforeach()
ament_execute_extensions(robot_description_generators)
# Re-run CMake when a package is first installed into this workspace, so a generator
# added later is picked up by the next build.
get_filename_component(_install_base "${CMAKE_INSTALL_PREFIX}" DIRECTORY)
set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${_install_base}")
if(IS_DIRECTORY "${CMAKE_INSTALL_PREFIX}/share/ament_index/resource_index/packages")
  set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS
    "${CMAKE_INSTALL_PREFIX}/share/ament_index/resource_index/packages")
endif()

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()

  find_package(ament_cmake_pytest REQUIRED)
  ament_add_pytest_test(test_models test/test_models.py)
endif()

ament_package()
