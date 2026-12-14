# Changelog

All notable changes to QtLogger will be documented in this file.

## [Unreleased]

## [0.13.0]

### Added

- Availability macros `QTLOGGER_HAS_*` for all sink, formatter, filter, and attribute handler modules (e.g. `QTLOGGER_HAS_ANDROIDLOGSINK`, `QTLOGGER_HAS_HTTPSINK`, `QTLOGGER_HAS_HOSTINFOATTRS`)
- GitHub release archives now package both static and shared libraries together

### Changed

- Renamed `OslogSink` and `OslogSinkPtr` to `AppleOSLogSink` and `AppleOSLogSinkPtr`
- Replaced `QTLOGGER_OSLOG` with automatic `Q_OS_APPLE` detection
- Replaced `QTLOGGER_ANDROIDLOG` with automatic `Q_OS_ANDROID` detection
- Replaced `QTLOGGER_SYSLOG` with automatic Unix detection (`Q_OS_UNIX` excluding Apple and Android; CMake checks for `syslog.h`)

## [0.12.1]

### Added

- GitHub releases now include a Windows x64 ZIP and separate macOS archives for Apple Silicon and Intel, alongside the Linux x64 and header-only archives

## [0.12.0]

### Changed

- CMake examples and tests are now opt-in via `QTLOGGER_EXAMPLES` and `QTLOGGER_TESTS`, replacing `QTLOGGER_NO_EXAMPLES` and `QTLOGGER_NO_TESTS`
- qmake builds a static library by default; use `qtlogger_library` for a shared library and `qtlogger_examples` to build examples
- Renamed the systemd journal build options to `QTLOGGER_SDJOURNAL` in CMake and `qtlogger_sdjournal` in qmake
- Renamed the internal diagnostics option and macro to `QTLOGGER_INTERNAL_DEBUG` in CMake and C++, and `qtlogger_internal_debug` in qmake
- CMake and qmake report the Qt version, Qt installation path, and enabled QtLogger build options

### Fixed

- Header-only mode failed to compile with `QTLOGGER_ANDROIDLOG` or `QTLOGGER_OSLOG` defined
- `HttpSink` now builds with threading disabled, and CMake skips examples that require a dedicated logger thread in that configuration
- `SdJournalSink` writes a single entry per message and handles missing function and category context
- qmake automatically links `libsystemd` when `qtlogger_sdjournal` is enabled
- Conan source exports include the README required by CPack

## [0.11.2]

### Fixed

- `LogMessage` failed to compile with GCC 15 because of `noexcept` on the defaulted constructor; `noexcept` is removed from all `LogMessage` constructors, as they may allocate (#3)
- Header-only mode no longer requires a manual `QTLOGGER_STATIC` define (#5)

## [0.11.1]

### Fixed

- Renamed `stdout`/`stderr` local variables in `configure()` to `stdoutSink`/`stderrSink` to avoid Windows macro conflicts
- Reverse iterator usage in `SortedPipeline` insertion methods (`insertBetweenNearLeft`, `insertBetweenNearRight`)

## [0.11.0]

### Added

- Conan package recipe for qtlogger library
- CPack packaging configuration
- GitHub Actions CI and release workflows
- Telegram bot example
- Network support (`QTLOGGER_NETWORK`) — guarded for Sentry and Telegram examples
- Install rules and export targets to CMake

### Changed

- Project version is now read from `version.h` header
- Moved anonymous namespaces to `detail` namespace
- Normalized example `.pro` files to standard format

### Fixed

- Include path in `qtlogger_link.pri`
- Typo in `OSLOG` define name

## [0.10.0]

### Added

- `AppUuidAttr` for persistent application UUID (stored in user settings)
- `SysInfoAttrs` extended with `machine_unique_id` and `boot_unique_id` (Qt 5.11+)
- `SimplePipeline::addAppUuid()` method

### Changed

- Renamed `doc/` directory to `docs/`
- Use `qgetenv` for Sentry environment variables

## [0.9.0]

### Added

- Sentry integration: `SentryFormatter`, helper functions (`sentryUrl`, `sentryHeaders`, `checkSentryEnv`)
- `SysInfoAttrs` for collecting system information (OS, architecture, hostname)
- HTTP headers support for `HttpSink`
- `SimplePipeline` methods: `addSysInfo()`, `formatToSentry()`, HTTP sink with headers
- Sentry example and comprehensive documentation
- Unit tests for `SentryFormatter`

### Changed

- Improved documentation structure with comprehensive API reference
- Added badges and library comparison to README

## [0.8.0]

### Added

- `RotatingFileSink` with configurable rotation modes (by size, by time)
- `PrettyFormatter` with colorized output support
- Compact JSON formatting support

### Changed

- Refactored configuration API with `path` and rotating sink support
- Improved `OwnThreadHandler` thread safety with mutex guard
- Updated README with library comparison table and new examples

## [0.7.1]

### Added

- `demo_showcase` example demonstrating QtLogger features

### Changed

- Refactored `OwnThreadHandler` thread/worker management for improved reliability
- Updated README with `moveToOwnThread()` usage examples
- Improved test suite to use `resetOwnThread()` in `OwnThreadHandler` tests

## [0.7.0]

### Added

- Colored console output support for `StdOutSink` and `StdErrSink`
- Project documentation (`ARCHITECTURE.md`, `FEATURES.md`)
- Version bump script

### Changed

- Bumped minimum requirement to C++17
- Updated project status to beta

## [0.6.0]

### Added

- `LevelFilter` for filtering messages by severity level
- Extended `PatternFormatter` with custom attributes, fixed-width formatting, truncation, and new placeholders (`%{shortfile}`, `%{func}`, `%{qthreadptr}`)
- `FunctionHandler` and `FunctionAttrHandler` for custom processing
- Steady clock timestamp in `LogMessage`
- CMake build system with CTest integration
- Comprehensive unit test suite
- New examples: `config_from_file`, `simple_config`

### Changed

- Renamed `OwnThreadPipeline` to `OwnThreadHandler`
- Renamed `TypedPipeline` to `SortedPipeline`
- Improved API: `operator<<` for pipeline configuration, virtual `flush()`, configurable sequence number name
- Better cross-platform compatibility and symbol export with `QTLOGGER_DECL_SPEC`

### Fixed

- Pattern formatter operator detection and formatting issues
- Thread ID type consistency
- Qt 5.14+ compatibility
