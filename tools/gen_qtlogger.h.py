#!/usr/bin/env python3

# Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>
# SPDX-License-Identifier: MIT

import argparse
import glob
import logging
import os
import re
import sys

root_dir = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "src", "qtlogger")
)
# Included file path -> preprocessor conditions of its first inclusion
included_files = {}

# QTLOGGER_* macros checked by the code that are not user options
internal_macros = {"QTLOGGER_DECL_SPEC", "QTLOGGER_LIBRARY", "QTLOGGER_STATIC", "QTLOGGER_INTERNAL_DEBUG"}

conditional_re = re.compile(r"^[ \t]*#[ \t]*(if|ifdef|ifndef|elif|else|endif)\b(.*)$", re.MULTILINE)


def normalize_condition(directive, expr):
    expr = " ".join(expr.split("//")[0].split())
    if directive == "ifdef":
        return f"defined({expr})"
    if directive == "ifndef":
        return f"!defined({expr})"
    match = re.fullmatch(r"defined\s*\(?\s*(\w+)\s*\)?", expr)
    return f"defined({match.group(1)})" if match else expr


def conditions_at(content, pos):
    """Return the stack of preprocessor conditions open at pos in content"""
    stack = []
    for match in conditional_re.finditer(content, 0, pos):
        directive, expr = match.group(1), match.group(2)
        if directive in ("if", "ifdef", "ifndef"):
            stack.append(normalize_condition(directive, expr))
        elif directive == "elif" and stack:
            stack[-1] += " | elif " + normalize_condition(directive, expr)
        elif directive == "else" and stack:
            stack[-1] += " | else"
        elif directive == "endif" and stack:
            stack.pop()
    return tuple(stack)


def include_replace(match, parent_path, parent_conditions):
    include_path = match.group(1)
    include_dir = os.path.dirname(parent_path)

    path = os.path.abspath(os.path.join(include_dir, include_path))
    if not os.path.exists(path):
        path = os.path.abspath(os.path.join(include_dir, "..", include_path))
    if not os.path.exists(path):
        sys.exit(f"Error: {parent_path}: included file not found: {include_path}")

    conditions = parent_conditions + conditions_at(match.string, match.start())

    if path in included_files:
        # The file is inlined only once, at its first inclusion. If that one is under
        # a condition that doesn't hold here, the content may be missing at this point.
        first = included_files[path]
        if first is not None and conditions[: len(first)] != first:
            logging.warning(
                f"{path} is first included under '{' && '.join(first)}', "
                f"but {parent_path} includes it under '{' && '.join(conditions) or 'no condition'}'"
            )
            included_files[path] = None  # warn once per file
        return ""

    included_files[path] = conditions

    logging.info("include " + path)

    content = f"\n// {os.path.basename(path)}\n"
    content += process_includes(path, conditions)
    content += f"\n// end {os.path.basename(path)}\n"
    return content


def process_includes(path, conditions=()):
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    content = re.sub(r"^// SPDX.*$", "", content, flags=re.MULTILINE)
    content = re.sub(r"^// Copyright.*$", "", content, flags=re.MULTILINE)
    content = re.sub(r'#\s*include "([^"]+)"', lambda m: include_replace(m, path, conditions), content)
    return content


def main():
    parser = argparse.ArgumentParser(description="Generate the single-header qtlogger.h")
    parser.add_argument(
        "-o",
        "--output",
        default=os.path.join(root_dir, "..", "..", "qtlogger.h"),
        help="Output file (default: qtlogger.h in the project root)",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Log every processed file")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s: %(message)s",
    )

    sources = [os.path.join(root_dir, "qtlogger.h")]
    all_cpp = sorted(glob.glob(os.path.join(root_dir, "**", "*.cpp"), recursive=True))
    # Exclude build directory (contains CMake and moc-generated files)
    sources += [f for f in all_cpp if "build" not in os.path.relpath(f, root_dir).split(os.sep)]

    result_code = []
    for path in sources:
        logging.info("append  " + path)
        result_code.append(f"\n// {os.path.basename(path)}\n")
        result_code.append(process_includes(path) + "\n")

    result_code = "\n".join(result_code)
    result_code = result_code.replace("#pragma once", "")
    result_code = re.sub(r"\n{3,}", "\n\n", result_code)

    options = set()
    for match in conditional_re.finditer(result_code):
        options.update(re.findall(r"\bQTLOGGER_\w+", match.group(2)))
    options = sorted(o for o in (options - internal_macros) if not o.startswith("QTLOGGER_HAS_"))

    with open(args.output, "w", encoding="utf-8") as file:
        file.write("// Copyright (C) 2024 Mikhail Yatsenko <mikhail.yatsenko@gmail.com>\n")
        file.write("// SPDX-License-Identifier: MIT\n\n")
        file.write("// QtLogger - Advanced thread-safe logging library for Qt 5 & Qt 6.\n")
        file.write("// Features: Async, JSON, HTTP sinks, Rotating files, and Colored console output.\n")
        file.write("// Easy integration with existing qDebug(), qInfo(), qWarning(), qCritical() calls.\n")
        file.write("//\n")
        file.write("// Documentation: https://github.com/yamixst/qtlogger\n\n")
        file.write("// This file is automatically generated. Please don't edit it.\n\n")
        file.write("#pragma once\n\n")
        for option in options:
            file.write(f"// #define {option}\n")
        file.write("\n")
        file.write("#define QTLOGGER_DECL_SPEC inline\n")
        file.write("\n")
        file.write("#ifndef QTLOGGER_STATIC\n")
        file.write("#    define QTLOGGER_STATIC\n")
        file.write("#endif\n")
        file.write(result_code)


if __name__ == "__main__":
    main()
