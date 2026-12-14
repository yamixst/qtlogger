// Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
// SPDX-License-Identifier: MIT

#pragma once

#include <QSharedPointer>

#include "stderrsink.h"
#include "androidlogsink.h"
#include "appleoslogsink.h"

namespace QtLogger {

#if defined(QTLOGGER_HAS_ANDROIDLOGSINK)
using PlatformStdSink = AndroidLogSink;
#elif defined(QTLOGGER_HAS_APPLEOSLOGSINK)
using PlatformStdSink = AppleOSLogSink;
#else
using PlatformStdSink = StdErrSink;
#endif

using PlatformStdSinkPtr = QSharedPointer<PlatformStdSink>;

}
