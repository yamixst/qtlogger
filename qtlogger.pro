# Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
# SPDX-License-Identifier: MIT

TEMPLATE = subdirs

SUBDIRS += src

qtlogger_examples:!qtlogger_no_examples {
    SUBDIRS += examples
    examples.depends = src
}

DISTFILES += \
    $$PWD/docs/qtlogger.conf.example \
    $$PWD/LICENSE \
    $$PWD/README.md
