cmake_minimum_required(VERSION 3.16)

if(NOT DEFINED QTLOGGER_PROJECT_VERSION)
    include("${CMAKE_CURRENT_LIST_DIR}/../../cmake/QtLoggerVersion.cmake")
endif()

include(GNUInstallDirs)

project(qtlogger VERSION ${QTLOGGER_PROJECT_VERSION} LANGUAGES CXX)

set(CMAKE_AUTOMOC ON)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

option(QTLOGGER_LIBRARY "Build as shared library" OFF)
option(QTLOGGER_INTERNAL_DEBUG "Enable internal QtLogger diagnostics" OFF)
option(QTLOGGER_NO_THREAD "Disable threading support" OFF)
option(QTLOGGER_NETWORK "Enable network support" OFF)
option(QTLOGGER_SDJOURNAL "Enable systemd journal support" OFF)

find_package(QT NAMES Qt6 Qt5 REQUIRED COMPONENTS Core)
set(QT_COMPONENTS Core)

if(QTLOGGER_NETWORK)
    list(APPEND QT_COMPONENTS Network)
endif()

find_package(Qt${QT_VERSION_MAJOR} REQUIRED COMPONENTS ${QT_COMPONENTS})

message(STATUS "QtLogger Qt ${Qt${QT_VERSION_MAJOR}_VERSION} from ${Qt${QT_VERSION_MAJOR}_DIR}")
foreach(option IN ITEMS
    QTLOGGER_EXAMPLES
    QTLOGGER_TESTS
    QTLOGGER_LIBRARY
    QTLOGGER_INTERNAL_DEBUG
    QTLOGGER_NO_THREAD
    QTLOGGER_NETWORK
    QTLOGGER_SDJOURNAL
)
    if(DEFINED ${option})
        if(${option})
            message(STATUS "  ${option}=ON")
        else()
            message(STATUS "  ${option}=OFF")
        endif()
    endif()
endforeach()

set(QTLOGGER_SOURCES
    attrhandlers/appinfoattrs.cpp
    attrhandlers/appuuidattr.cpp
    attrhandlers/seqnumberattr.cpp
    attrhandlers/sysinfoattrs.cpp
    configure.cpp
    filters/categoryfilter.cpp
    filters/duplicatefilter.cpp
    filters/regexpfilter.cpp
    formatters/jsonformatter.cpp
    formatters/patternformatter.cpp
    formatters/prettyformatter.cpp
    formatters/sentryformatter.cpp
    logger.cpp
    pipeline.cpp
    simplepipeline.cpp
    sinks/coloredconsole.cpp
    sinks/filesink.cpp
    sinks/iodevicesink.cpp
    sinks/rotatingfilesink.cpp
    sinks/signalsink.cpp
    sinks/stderrsink.cpp
    sinks/stdoutsink.cpp
    sortedpipeline.cpp
    utils.cpp
)

set(QTLOGGER_HEADERS
    attrhandler.h
    attrhandlers/appinfoattrs.h
    attrhandlers/appuuidattr.h
    attrhandlers/functionattrhandler.h
    attrhandlers/seqnumberattr.h
    attrhandlers/sysinfoattrs.h
    configure.h
    filter.h
    filters/categoryfilter.h
    filters/duplicatefilter.h
    filters/functionfilter.h
    filters/levelfilter.h
    filters/regexpfilter.h
    formatter.h
    formatters/functionformatter.h
    formatters/jsonformatter.h
    formatters/patternformatter.h
    formatters/prettyformatter.h
    formatters/sentryformatter.h
    formatters/qtlogmessageformatter.h
    functionhandler.h
    handler.h
    logger.h
    logger_global.h
    logmessage.h
    messagepatterns.h
    pipeline.h
    qtlogger.h
    sentry.h
    simplepipeline.h
    sink.h
    sinks/coloredconsole.h
    sinks/filesink.h
    sinks/iodevicesink.h
    sinks/platformstdsink.h
    sinks/rotatingfilesink.h
    sinks/signalsink.h
    sinks/stderrsink.h
    sinks/stdoutsink.h
    sortedpipeline.h
    utils.h
    version.h
)

if(NOT QTLOGGER_NO_THREAD)
    list(APPEND QTLOGGER_HEADERS ownthreadhandler.h)
endif()

if(QTLOGGER_NETWORK)
    list(APPEND QTLOGGER_SOURCES
        attrhandlers/hostinfoattrs.cpp
        sinks/httpsink.cpp
    )
    list(APPEND QTLOGGER_HEADERS
        attrhandlers/hostinfoattrs.h
        sinks/httpsink.h
    )
endif()

if(WIN32)
    list(APPEND QTLOGGER_SOURCES sinks/windebugsink.cpp)
    list(APPEND QTLOGGER_HEADERS sinks/windebugsink.h)
endif()

if(APPLE)
    list(APPEND QTLOGGER_SOURCES sinks/appleoslogsink.cpp)
    list(APPEND QTLOGGER_HEADERS sinks/appleoslogsink.h)
endif()

if(ANDROID)
    list(APPEND QTLOGGER_SOURCES sinks/androidlogsink.cpp)
    list(APPEND QTLOGGER_HEADERS sinks/androidlogsink.h)
elseif(UNIX AND NOT APPLE)
    list(APPEND QTLOGGER_SOURCES sinks/syslogsink.cpp)
    list(APPEND QTLOGGER_HEADERS sinks/syslogsink.h)
endif()

if(QTLOGGER_SDJOURNAL)
    list(APPEND QTLOGGER_SOURCES sinks/sdjournalsink.cpp)
    list(APPEND QTLOGGER_HEADERS sinks/sdjournalsink.h)
endif()

if(QTLOGGER_LIBRARY)
    add_library(qtlogger SHARED ${QTLOGGER_SOURCES} ${QTLOGGER_HEADERS})
else()
    add_library(qtlogger STATIC ${QTLOGGER_SOURCES} ${QTLOGGER_HEADERS})
endif()

add_library(qtlogger::qtlogger ALIAS qtlogger)

set_target_properties(qtlogger PROPERTIES
    VERSION ${PROJECT_VERSION}
    SOVERSION ${PROJECT_VERSION_MAJOR}
    EXPORT_NAME qtlogger
)

target_link_libraries(qtlogger PUBLIC Qt${QT_VERSION_MAJOR}::Core)
if(QTLOGGER_NETWORK)
    target_link_libraries(qtlogger PUBLIC Qt${QT_VERSION_MAJOR}::Network)
endif()

target_compile_definitions(qtlogger PRIVATE QTLOGGER_LIBRARY)

if(NOT QTLOGGER_LIBRARY)
    target_compile_definitions(qtlogger PUBLIC QTLOGGER_STATIC)
endif()

if(QTLOGGER_INTERNAL_DEBUG)
    target_compile_definitions(qtlogger PRIVATE QTLOGGER_INTERNAL_DEBUG)
endif()

if(QTLOGGER_NO_THREAD)
    target_compile_definitions(qtlogger PUBLIC QTLOGGER_NO_THREAD)
endif()

if(QTLOGGER_NETWORK)
    target_compile_definitions(qtlogger PUBLIC QTLOGGER_NETWORK)
endif()

if(APPLE)
    target_compile_definitions(qtlogger PUBLIC QTLOGGER_APPLE_OSLOG)
endif()

if(ANDROID)
    target_compile_definitions(qtlogger PUBLIC QTLOGGER_ANDROIDLOG)
endif()

if(UNIX AND NOT APPLE AND NOT ANDROID)
    target_compile_definitions(qtlogger PUBLIC QTLOGGER_SYSLOG)
endif()

if(QTLOGGER_SDJOURNAL)
    target_compile_definitions(qtlogger PUBLIC QTLOGGER_SDJOURNAL)
    # Find and link libsystemd
    find_package(PkgConfig QUIET)
    if(PkgConfig_FOUND)
        pkg_check_modules(SYSTEMD libsystemd)
        if(SYSTEMD_FOUND)
            target_link_libraries(qtlogger PRIVATE ${SYSTEMD_LIBRARIES})
            target_include_directories(qtlogger PRIVATE ${SYSTEMD_INCLUDE_DIRS})
        endif()
    endif()
endif()

target_include_directories(qtlogger
    PUBLIC
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}>
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/..>
        $<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>
    PRIVATE
        ${CMAKE_CURRENT_SOURCE_DIR}
)

install(TARGETS qtlogger
    EXPORT qtloggerTargets
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
)

install(DIRECTORY ${CMAKE_CURRENT_SOURCE_DIR}/
    DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}/qtlogger
    FILES_MATCHING
    PATTERN "*.h"
)
