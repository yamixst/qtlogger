#pragma once

#define QTLOGGER_HAS_APPINFOATTRS

#include <QSharedPointer>

#include "../attrhandler.h"
#include "../logger_global.h"

namespace QtLogger {

class QTLOGGER_EXPORT AppInfoAttrs : public AttrHandler
{
public:
    AppInfoAttrs();

    QVariantHash attributes(const LogMessage &lmsg) override;

private:
    QVariantHash m_attrs;
};

using AppInfoAttrsPtr = QSharedPointer<AppInfoAttrs>;

} // namespace QtLogger
