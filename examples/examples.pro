# Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
# SPDX-License-Identifier: MIT

TEMPLATE = subdirs

SUBDIRS += one_line_config \
           simple_config \
           config_from_file \
           pattern_formatter \
           file_rotation

qtlogger_network {
    SUBDIRS += sentry_example telegram_bot
}
