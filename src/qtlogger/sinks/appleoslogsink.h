// Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
// SPDX-License-Identifier: MIT

#pragma once

#ifdef QTLOGGER_APPLE_OSLOG

#include <QSharedPointer>

#include "../sink.h"
#include "../logger_global.h"

namespace QtLogger {

class QTLOGGER_EXPORT AppleOSLogSink : public Sink
{
public:
    void send(const LogMessage &lmsg);
};

using AppleOSLogSinkPtr = QSharedPointer<AppleOSLogSink>;

} // namespace QtLogger

#endif // QTLOGGER_APPLE_OSLOG
