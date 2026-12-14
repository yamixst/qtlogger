// Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
// SPDX-License-Identifier: MIT

#pragma once

#define QTLOGGER_HAS_STDOUTSINK

#include <QSharedPointer>

#include "../logger_global.h"
#include "../sink.h"
#include "coloredconsole.h"

namespace QtLogger {

class QTLOGGER_EXPORT StdOutSink : public Sink, public ColoredConsole
{
public:
    explicit StdOutSink(ColorMode colorMode = ColorMode::Never);

    void send(const LogMessage &lmsg) override;
    bool flush() override;

protected:
    bool isTty() const override;
};

using StdOutSinkPtr = QSharedPointer<StdOutSink>;

} // namespace QtLogger
