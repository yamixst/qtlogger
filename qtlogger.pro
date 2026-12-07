# Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
# SPDX-License-Identifier: MIT

TEMPLATE = subdirs

SUBDIRS += src

qtlogger_examples {
    SUBDIRS += examples
    examples.depends = src
}

message(QtLogger Qt $$[QT_VERSION] from $$[QT_INSTALL_PREFIX])

qtlogger_library_state = OFF
CONFIG(qtlogger_library, qtlogger_static|qtlogger_library): qtlogger_library_state = ON
message(qtlogger_library=$$qtlogger_library_state)

qtlogger_options = qtlogger_examples \
                   qtlogger_internal_debug \
                   qtlogger_no_thread \
                   qtlogger_network \
                   qtlogger_sdjournal
for(option, qtlogger_options) {
    contains(CONFIG, $$option): message($${option}=ON)
    else: message($${option}=OFF)
}

DISTFILES += \
    $$PWD/docs/qtlogger.conf.example \
    $$PWD/LICENSE \
    $$PWD/README.md
