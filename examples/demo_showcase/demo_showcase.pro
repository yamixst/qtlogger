# SPDX-FileCopyrightText: 2026 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
# SPDX-License-Identifier: MIT

TEMPLATE = app

TARGET = demo_showcase

CONFIG += qt
QT -= gui

include(../../qtlogger_link.pri)

SOURCES += $$PWD/main.cpp
