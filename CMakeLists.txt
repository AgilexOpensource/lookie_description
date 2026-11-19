cmake_minimum_required(VERSION 3.5)
project(lookie_description)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY urdf launch rviz config
  DESTINATION share/${PROJECT_NAME}
)

include(cmake/glb_urdf.cmake)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
