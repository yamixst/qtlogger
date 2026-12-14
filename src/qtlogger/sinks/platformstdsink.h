// Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
// SPDX-License-Identifier: MIT

#pragma once

#include <QSharedPointer>

#include "stderrsink.h"

#ifdef QTLOGGER_ANDROIDLOG
#    include "androidlogsink.h"
#endif

#ifdef QTLOGGER_APPLE_OSLOG
#    include "appleoslogsink.h"
#endif

namespace QtLogger {

#if defined(QTLOGGER_ANDROIDLOG)
using PlatformStdSink = AndroidLogSink;
#elif defined(QTLOGGER_APPLE_OSLOG)
using PlatformStdSink = AppleOSLogSink;
#else
using PlatformStdSink = StdErrSink;
#endif

using PlatformStdSinkPtr = QSharedPointer<PlatformStdSink>;

}
