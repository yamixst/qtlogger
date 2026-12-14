# Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
# SPDX-License-Identifier: MIT

# Usage example
#
# app.pro:
# SUBDIRS += 3rdparty/qtlogger
#
# src/src.pro:
# include(../3rdparty/qtlogger/qtlogger_link.pri)
# Pass optional settings such as qtlogger_library and qtlogger_network
# to both the QtLogger project and the application project.

CONFIG += c++17

!CONFIG(qtlogger_library, qtlogger_static|qtlogger_library) {
    DEFINES *= QTLOGGER_STATIC
}

qtlogger_no_thread {
    DEFINES *= QTLOGGER_NO_THREAD
}

qtlogger_network {
    DEFINES *= QTLOGGER_NETWORK
    QT *= network
}

macos | ios {
    DEFINES *= QTLOGGER_APPLE_OSLOG
}

linux:android {
    DEFINES *= QTLOGGER_ANDROIDLOG
}

unix:!android {
    DEFINES *= QTLOGGER_SYSLOG
}

isEmpty(QTLOGGER_TARGET) {
    QTLOGGER_TARGET = qtlogger
}

isEmpty(QTLOGGER_TARGET_FILE_NAME) {
    CONFIG(qtlogger_library, qtlogger_static|qtlogger_library) {
        QTLOGGER_TARGET_FILE_NAME = $${QMAKE_PREFIX_SHLIB}$${QTLOGGER_TARGET}.$${QMAKE_EXTENSION_SHLIB}
    } else {
        QTLOGGER_TARGET_FILE_NAME = $${QMAKE_PREFIX_STATICLIB}$${QTLOGGER_TARGET}.$${QMAKE_EXTENSION_STATICLIB}
    }
}

isEmpty(QTLOGGER_OUT_PWD) {
    QTLOGGER_OUT_PWD = $$clean_path($$OUT_PWD/$$relative_path($$PWD/src/qtlogger, $$_PRO_FILE_PWD_))
}
isEmpty(QTLOGGER_OUT_FILE) {
    QTLOGGER_OUT_FILE = $$QTLOGGER_OUT_PWD/$$QTLOGGER_TARGET_FILE_NAME
}

INCLUDEPATH += $$PWD/src

PRE_TARGETDEPS += $$QTLOGGER_OUT_FILE

CONFIG(qtlogger_library, qtlogger_static|qtlogger_library) {
    LIBS += -L$$QTLOGGER_OUT_PWD -l$$QTLOGGER_TARGET
} else {
    LIBS += $$quote($$QTLOGGER_OUT_FILE)
}

qtlogger_sdjournal {
    DEFINES *= QTLOGGER_SDJOURNAL
    # The static QtLogger archive must precede libsystemd on the link line.
    LIBS += -lsystemd
}
