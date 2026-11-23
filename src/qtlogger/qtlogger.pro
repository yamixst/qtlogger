# Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
# SPDX-License-Identifier: MIT

TEMPLATE = lib

!isEmpty(QTLOGGER_TARGET) {
    TARGET = $$QTLOGGER_TARGET
}
else {
    TARGET = qtlogger
}

QT -= gui

CONFIG -= debug_and_release
CONFIG *= warn_on

CONFIG(qtlogger_library, qtlogger_static|qtlogger_library) {
    DEFINES *= QTLOGGER_LIBRARY
} else {
    CONFIG += staticlib
}

include($$PWD/qtlogger.pri)

unix {
    target.path = /usr/lib
}
!isEmpty(target.path): INSTALLS += target
