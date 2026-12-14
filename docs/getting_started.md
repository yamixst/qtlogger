[QtLogger Docs](index.md) > Getting Started

# Getting Started

This guide will help you integrate QtLogger into your Qt project and get logging up and running quickly.

---

## Table of Contents

- [Installation](#installation)
  - [Option 1: Header-Only (Simplest)](#option-1-header-only-simplest)
  - [Option 2: CMake](#option-2-cmake)
  - [Option 3: qmake](#option-3-qmake)
- [Build Options](#build-options)
- [Hello World](#hello-world)
- [Preprocessor Macros](#preprocessor-macros)
- [Next Steps](#next-steps)

---

## Installation

QtLogger offers multiple integration options depending on your project's needs.

### Option 1: Header-Only (Simplest)

The simplest approach is to use QtLogger as a single header file. Just copy [`qtlogger.h`](https://github.com/yamixst/qtlogger/raw/refs/heads/main/qtlogger.h) to your project directory and include it:

```cpp
#include "qtlogger.h"
```

This approach requires no build configuration changes and works immediately.

### Option 2: CMake

For CMake-based projects, add QtLogger as a subdirectory and link against it:

```cmake
# Add QtLogger subdirectory
add_subdirectory(path/to/qtlogger)

# Link your target
target_link_libraries(your_target PRIVATE qtlogger)
```

### Option 3: qmake

For qmake projects, include the QtLogger `.pri` file in your `.pro` file:

```qmake
# In your project's .pro file
include(path/to/qtlogger/qtlogger_link.pri)
```

---

## Build Options

By default, both build systems build a static library with threading support. CMake options default to `OFF`. Enable CMake options with `-DNAME=ON` and qmake options with `CONFIG+=name`.

| Effect | CMake option | qmake `CONFIG` flag |
| --- | --- | --- |
| Build the examples | `QTLOGGER_EXAMPLES` | `qtlogger_examples` |
| Build the tests | `QTLOGGER_TESTS` | — |
| Build a shared library | `QTLOGGER_LIBRARY` | `qtlogger_library` |
| Enable QtLogger debug output | `QTLOGGER_INTERNAL_DEBUG` | `qtlogger_internal_debug` |
| Disable threading support | `QTLOGGER_NO_THREAD` | `qtlogger_no_thread` |
| Enable network support for `HttpSink` and `HostInfoAttrs` | `QTLOGGER_NETWORK` | `qtlogger_network` |
| Enable `SdJournalSink` on Linux (requires `libsystemd`) | `QTLOGGER_SDJOURNAL` | `qtlogger_sdjournal` |

Use `qtlogger_static` to explicitly select a static library in qmake. When both library flags are present, the last one in `CONFIG` takes precedence.

### Build with CMake

From the repository root, configure and build with examples, tests, and network support enabled.

```bash
cmake -S . -B build \
    -DQTLOGGER_EXAMPLES=ON \
    -DQTLOGGER_TESTS=ON \
    -DQTLOGGER_NETWORK=ON
cmake --build build
ctest --test-dir build --output-on-failure
```

Pass `-DCMAKE_PREFIX_PATH=/path/to/qt` to point CMake at a specific Qt installation. The configuration output shows the Qt version, the selected Qt CMake package directory, and the effective QtLogger options.

### Build with qmake

From the repository root, configure and build with examples and network support enabled.

```bash
mkdir -p build-qmake
cd build-qmake
qmake -recursive ../qtlogger.pro "CONFIG+=qtlogger_examples qtlogger_network"
make
```

Run the `qmake` executable from the Qt installation you want to use. Some Qt 6 packages name it `qmake6`. The configuration output shows the Qt version, installation prefix, and effective QtLogger options.

---

## Hello World

Here's the minimal example to get QtLogger working:

```cpp
#include <QCoreApplication>
#include "qtlogger.h"

int main(int argc, char *argv[])
{
    QCoreApplication app(argc, argv);
    
    // Configure with default settings (pretty colored output to stderr)
    gQtLogger.configure();
    
    // Use standard Qt logging macros - they now go through QtLogger
    qDebug() << "Debug message";
    qInfo() << "Info message";
    qWarning() << "Warning message";
    qCritical() << "Critical message";
    
    return app.exec();
}
```

The `gQtLogger.configure()` call sets up:
- Colored pretty output to stderr
- A formatter with timestamp, log level, category, and message

### Logging to a File

To add file logging with rotation:

```cpp
#include <QCoreApplication>
#include "qtlogger.h"

int main(int argc, char *argv[])
{
    QCoreApplication app(argc, argv);
    
    // Configure with rotating file output
    gQtLogger.configure("app.log",           // Log file path
                        1024 * 1024,          // Max file size (1 MB)
                        5,                    // Keep 5 rotated files
                        QtLogger::RotatingFileSink::Compression);  // Compress old files
    
    qDebug() << "Application started";
    
    return app.exec();
}
```

### Using Fluent API

For more control, use the fluent API:

```cpp
#include <QCoreApplication>
#include "qtlogger.h"

int main(int argc, char *argv[])
{
    QCoreApplication app(argc, argv);
    
    gQtLogger
        .filterLevel(QtWarningMsg)           // Only warnings and above
        .format("%{time} [%{type}] %{message}")
        .sendToStdErr();
    
    // Important: call this when using fluent API
    gQtLogger.installMessageHandler();
    
    qDebug() << "This won't be shown";       // Filtered out
    qWarning() << "This will be shown";
    
    return app.exec();
}
```

> **Note**: When using the fluent API instead of `configure()`, you must explicitly call `gQtLogger.installMessageHandler()` to activate the logger.

---

## Preprocessor Macros

### Feature Macros

| Macro | Effect |
| --- | --- |
| `QTLOGGER_INTERNAL_DEBUG` | Enables internal QtLogger diagnostics, including messages emitted while loading its configuration. The CMake option `QTLOGGER_INTERNAL_DEBUG` and the qmake flag `qtlogger_internal_debug` set this macro. |
| `QTLOGGER_NO_THREAD` | Disables QtLogger threading support, including the dedicated logging thread and thread synchronization. Use it in single-threaded applications. |
| `QTLOGGER_NETWORK` | Enables `HttpSink` for sending logs to HTTP endpoints and `HostInfoAttrs` for adding host information. Requires Qt Network. |
| `QTLOGGER_SYSLOG` | Enables `SyslogSink` on platforms with Unix syslog. |
| `QTLOGGER_SDJOURNAL` | Enables `SdJournalSink` for the systemd journal on Linux. Requires `libsystemd`. |
| `QTLOGGER_ANDROIDLOG` | Enables `AndroidLogSink` for Android logcat. |
| `QTLOGGER_APPLE_OSLOG` | Enables `AppleOSLogSink` for Apple Unified Logging on macOS and iOS. |

When building the library, use the [build options](#build-options) so CMake or qmake can set the macros and include the corresponding sources and dependencies. Both build systems enable `QTLOGGER_ANDROIDLOG` on Android and `QTLOGGER_APPLE_OSLOG` on macOS and iOS. CMake enables `QTLOGGER_SYSLOG` on Unix other than Apple platforms and Android. qmake enables it in its `unix:!android` scope.

For header-only integration, define the feature macros before including `qtlogger.h`, or pass them as compile definitions to your application target. Use the same definitions in every translation unit that includes the header. When enabling network or journal support, also link Qt Network or `libsystemd`, respectively.

```cpp
#define QTLOGGER_INTERNAL_DEBUG
#define QTLOGGER_NO_THREAD
#include "qtlogger.h"
```

### Library and Internal Macros

| Macro | Purpose |
| --- | --- |
| `QTLOGGER_STATIC` | Selects declarations without export or import attributes for static library builds. The single-header distribution also defines it. |
| `QTLOGGER_LIBRARY` | Marks compilation of the library itself. For shared builds, it selects symbol export. The CMake option with the same name selects the shared library target. |
| `QTLOGGER_EXPORT` | Expands to the appropriate symbol export or import attribute for shared builds and to an empty expansion for static builds. |
| `QTLOGGER_DECL_SPEC` | Expands to `inline` in the single-header distribution and is empty by default in the compiled library. |
| `QTLOGGER_VERSION` | Holds the QtLogger version token. |
| `QTLOGGER_SYSLOG_LOG_PID` | Supplies the syslog option value for including the process ID. |
| `QTLOGGER_SYSLOG_LOG_USER` | Supplies the syslog facility value for user-level messages. |

The build options `QTLOGGER_EXAMPLES` and `QTLOGGER_TESTS` select CMake targets. Use `QTLOGGER_SDJOURNAL` to enable the systemd journal sink. The `QTLOGGER_JOURNAL` name appears only in a comment in the single-header distribution.

---

## Using Logging Categories

QtLogger fully supports Qt's logging categories:

```cpp
#include <QCoreApplication>
#include <QLoggingCategory>
#include "qtlogger.h"

// Define logging categories
Q_LOGGING_CATEGORY(lcNetwork, "network")
Q_LOGGING_CATEGORY(lcDatabase, "database")

int main(int argc, char *argv[])
{
    QCoreApplication app(argc, argv);
    
    gQtLogger.configure();
    
    // Use category-specific logging
    qCDebug(lcNetwork) << "Connecting to server...";
    qCInfo(lcDatabase) << "Database initialized";
    qCWarning(lcNetwork) << "Connection timeout";
    
    return app.exec();
}
```

Categories can be filtered using `filterCategory()`:

```cpp
gQtLogger
    .filterCategory("network.debug=false")  // Disable network debug logs
    .formatPretty()
    .sendToStdErr();

gQtLogger.installMessageHandler();
```

---

## Next Steps

Now that you have QtLogger running, explore these topics:

| Topic | Description |
|-------|-------------|
| [Architecture](architecture.md) | Understand how pipelines, handlers, and message flow work |
| [Configuration](configuration.md) | Learn all configuration options including INI files |
| [API Reference](api/index.md) | Complete reference for all classes and methods |
| [Advanced Usage](advanced.md) | Async logging, thread safety, custom handlers |

---

## Navigation

| Previous | Next |
|----------|------|
| [← Index](index.md) | [Architecture →](architecture.md) |