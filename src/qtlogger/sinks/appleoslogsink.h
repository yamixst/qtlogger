// Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
// SPDX-License-Identifier: MIT

#pragma once

#include <QtGlobal>

#ifdef Q_OS_APPLE

#define QTLOGGER_HAS_APPLEOSLOGSINK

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

#endif // Q_OS_APPLE
