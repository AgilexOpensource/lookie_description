# Copyright 2026 Agilex Robotics
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

option(LOOKIE_DESCRIPTION_ENABLE_GLB
  "Install GLB meshes and *_glb.urdf files generated at build time" OFF)

if(NOT LOOKIE_DESCRIPTION_ENABLE_GLB)
  return()
endif()

set(LOOKIE_GLB_CONVERTER_DIR "" CACHE PATH
  "Directory with convert_meshes_to_glb.py and convert_meshes_to_glb.cpp. Empty clones the Git repository into the build tree.")
set(LOOKIE_GLB_CONVERTER_GIT_REPOSITORY
  "https://github.com/AgilexOpensource/convert_meshes_to_glb.git"
  CACHE STRING "Git repository cloned when LOOKIE_GLB_CONVERTER_DIR is empty")
set(LOOKIE_GLB_CONVERTER_GIT_TAG "master" CACHE STRING
  "Git branch or tag cloned when LOOKIE_GLB_CONVERTER_DIR is empty")

find_package(Python3 REQUIRED COMPONENTS Interpreter)

find_program(LOOKIE_GXX g++)
if(NOT LOOKIE_GXX)
  message(FATAL_ERROR "LOOKIE_DESCRIPTION_ENABLE_GLB=ON requires g++ (apt install g++)")
endif()

find_library(LOOKIE_ASSIMP assimp)
if(NOT LOOKIE_ASSIMP)
  message(FATAL_ERROR
    "LOOKIE_DESCRIPTION_ENABLE_GLB=ON requires libassimp (apt install libassimp-dev)")
endif()

if(LOOKIE_GLB_CONVERTER_DIR)
  get_filename_component(LOOKIE_GLB_CONVERTER_DIR "${LOOKIE_GLB_CONVERTER_DIR}" ABSOLUTE)
  if(NOT EXISTS "${LOOKIE_GLB_CONVERTER_DIR}/convert_meshes_to_glb.py"
      OR NOT EXISTS "${LOOKIE_GLB_CONVERTER_DIR}/convert_meshes_to_glb.cpp")
    message(FATAL_ERROR
      "LOOKIE_GLB_CONVERTER_DIR=${LOOKIE_GLB_CONVERTER_DIR} is missing convert_meshes_to_glb.py or convert_meshes_to_glb.cpp")
  endif()
else()
  find_program(LOOKIE_GIT git)
  if(NOT LOOKIE_GIT)
    message(FATAL_ERROR
      "LOOKIE_DESCRIPTION_ENABLE_GLB=ON without LOOKIE_GLB_CONVERTER_DIR requires git")
  endif()
endif()

set(_lookie_glb_script "${CMAKE_CURRENT_SOURCE_DIR}/cmake/export_glb_urdf.sh")
set(_lookie_glb_out "${CMAKE_CURRENT_BINARY_DIR}/urdf_glb")
set(_lookie_glb_run "${CMAKE_CURRENT_BINARY_DIR}/convert_meshes_to_glb_run")
set(_lookie_glb_stamp "${CMAKE_CURRENT_BINARY_DIR}/urdf_glb.stamp")
file(MAKE_DIRECTORY "${_lookie_glb_out}")

add_custom_target(lookie_description_glb ALL
  COMMAND bash "${_lookie_glb_script}"
    "${CMAKE_CURRENT_SOURCE_DIR}/urdf"
    "${_lookie_glb_out}"
    "${LOOKIE_GLB_CONVERTER_DIR}"
    "${_lookie_glb_run}"
    "${LOOKIE_GLB_CONVERTER_GIT_REPOSITORY}"
    "${LOOKIE_GLB_CONVERTER_GIT_TAG}"
    "${_lookie_glb_stamp}"
    "${Python3_EXECUTABLE}"
  COMMENT "Converting lookie_description meshes to GLB"
  VERBATIM
)

install(
  DIRECTORY "${_lookie_glb_out}/"
  DESTINATION share/${PROJECT_NAME}/urdf
)
