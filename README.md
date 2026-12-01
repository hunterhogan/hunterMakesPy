<!-- path-sync copy -n hunterhogan -->
# hunterMakesPy

Utilities for converting mixed input to integers, calculating CPU limits, handling None values, importing code dynamically, and manipulating nested data.

[![pip install hunterMakesPy](https://img.shields.io/badge/pip%20install-hunterMakesPy-gray.svg?colorB=3b434b)](https://pypi.org/project/hunterMakesPy/)

## Validate, Convert, and Parse Inputs

### Convert Mixed Input to Validated Integers

Accepts strings, floats, complex numbers, and UTF-8 binary data and returns a list of validated integers. Ambiguous or incompatible values produce descriptive errors.

```python
from hunterMakesPy.parseParameters import intInnit

ports = intInnit(["8080", 443, "22"], "server_ports")
# Returns: [8080, 443, 22]
```

### Calculate Concurrency Limits from Flexible Specifications

Pass `0.75` for 75% of CPUs, `True` for 1 CPU, `4` for exactly 4 CPUs, or `-2` to reserve 2 CPUs.

```python
from hunterMakesPy.parseParameters import defineConcurrencyLimit

workers = defineConcurrencyLimit(limit=0.75)  # 6 on an 8-core machine
```

### Interpret Strings as Boolean or None

Parse string values such as `"true"`, `"false"`, or `"none"` into their Python equivalents without raising exceptions on mismatch.

```python
from hunterMakesPy.parseParameters import oopsieKwargsie

oopsieKwargsie("True")   # Returns: True
oopsieKwargsie("none")   # Returns: None
oopsieKwargsie("hello")  # Returns: "hello"
```

## Eliminate None with Runtime Validation

Convert `Type | None` return annotations to `Type` by raising at runtime if the value is `None`. Removes `None`-checking noise from downstream code and satisfies type checkers.

```python
from hunterMakesPy import raiseIfNone

config = raiseIfNone(getConfig(), "Missing configuration")
```

## Annotate Functions Whose Names You Read

Annotate a function with `CallableFunction` instead of `Callable` when your code reads `__name__`. `CallableFunction[[int, int], int]` checks a signature the same way that `Callable[[int, int], int]` does, and type checkers also accept `__name__` and `__qualname__`.

```python
from hunterMakesPy import CallableFunction
from operator import add

direction: CallableFunction[[int, int], int] = add
direction.__name__  # "add"
```

## Replace Ambiguous Numeric Literals with Semantic Names

Use `decreasing` instead of `-1`, `inclusive` for boundary adjustments, and `zeroIndexed` for index conversions. Intent becomes explicit and the code reads as prose.

```python
from hunterMakesPy import decreasing, inclusive, zeroIndexed

rangeEnd = lengthSequence + inclusive
indexLast = lengthSequence - zeroIndexed
step = decreasing
```

## Color Terminal Text with High-Contrast Pairs

`ansiColor` holds 21 ANSI escape sequences, and each sequence sets both the text color and the background color, such as `ansiColor.YellowOnRed`. Write `ansiColorReset` after the colored text.

```python
from hunterMakesPy import ansiColor, ansiColorReset

print(f"{ansiColor.GreenOnBlack}Success{ansiColorReset}")
```

## Import Modules by Dot-Notation Path or File Path

Load functions or classes from `"scipy.signal.windows"` or `"path/to/file.py"` without manual module-loading boilerplate.

```python
from hunterMakesPy.kitFilesystem import importLogicalPath2Identifier, importPathFilename2Identifier

windowFunction = importLogicalPath2Identifier("scipy.signal.windows", "hann")
parse = importPathFilename2Identifier("path/to/asdl.py", "parse")
```

## Create Directories Safely and Write Files with Formatting

Write to `"deep/nested/path/file.txt"` and parent directories are created automatically. `appendStringToHere` adds text to the end of a file. `writePython` removes unused imports and sorts import statements before writing.

```python
from hunterMakesPy.kitFilesystem import appendStringToHere, writePython, writeStringToHere

writeStringToHere("content", "nested/dirs/file.txt")         # Creates dirs
appendStringToHere("more content", "nested/dirs/file.txt")   # Adds to the end
writePython(sourceCode, "output/module.py")                  # Formats, then writes
```

## Extract Strings from Arbitrarily Nested Data

Recursively traverse dictionaries, lists, tuples, sets, and other iterables and collect a string for every key and value into a flat list. Numbers and other values contribute their `str` representations, and functions contribute their names.

```python
from hunterMakesPy.dataStructures import stringItUp

strings = stringItUp({"users": ["alice"], "config": {"host": "localhost"}})
# Returns: ["users", "alice", "config", "host", "localhost"]
```

## Merge Dictionaries with List Values

Combine `{"a": [1, 2]}` and `{"a": [3], "b": [4]}` into `{"a": [1, 2, 3], "b": [4]}` with optional deduplication and sorting.

```python
from hunterMakesPy.dataStructures import updateExtendPolishDictionaryLists

merged = updateExtendPolishDictionaryLists(
    {"servers": ["chicago"]},
    {"servers": ["tokyo", "chicago"]},
    destroyDuplicates=True,
)
# Returns: {"servers": ["chicago", "tokyo"]}
```

## Compress NumPy Arrays to Self-Decoding Strings

Encode repetitive patterns and consecutive sequences using run-length encoding and Python `range` syntax. The resulting string evaluates back to the original data.

```python
import numpy
from hunterMakesPy.dataStructures import autoDecodingRLE

encoded = autoDecodingRLE(numpy.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 9, 9, 13, 13, 13, 13, 13, 21]))
# Returns: "[*range(10)]+[9]*3+[13]*5+[21]"
```

## Configure Package Metadata at Runtime

`PackageSettings` resolves the package name, the installation path, and the default file extension
automatically. Packaging fixes the name: for an installed package, `PackageSettings` reads the name
that packaging copied from `pyproject.toml` into the package's metadata, so the `pyproject.toml` in
the current working directory cannot change it. Installation fixes the path. The default file
extension is `.pyi` for a package classified `Typing :: Stubs Only` and `.py` otherwise; pass
`fileExtension` to choose another, such as `.pyx`.

```python
from hunterMakesPy import PackageSettings

settings = PackageSettings(identifierPackageFALLBACK="myPackage")
```

## Report the Call That Broke a Test

Import assertion functions that name the function and the arguments in the failure message, so a failing parameterized test shows exactly which call produced the wrong value. `assert_array_equal` and `assert_allclose` do the same for NumPy arrays.

```python
from hunterMakesPy.tests import assertEqualTo

assertEqualTo(intInnit(["8080", 443]), [8080, 443], intInnit.__name__, ["8080", 443])
```

<!-- === DO_NOT_EDIT: path-sync hunterhogan === -->
## My recovery

[![2011 August: Homeless since](https://img.shields.io/badge/2011_August-Homeless_since-blue?style=flat)](https://HunterThinks.com/support)
![License: CC BY-NC 4.0](https://img.shields.io/badge/license-CC%20BY--NC%204.0-blue.svg)

By law, authors retain their copyrights unless they grant exceptions. The Creative Commons Attribution-NonCommercial 4.0 International Deed outlines how you may use this work.

The restriction on commercial use (without a license) limits advantage-taking, unjust enrichment, and exploitation. You would be morally wrong if you were to enrich yourself by using this work while I am denied healthcare, housing, security of property, and the safety of my person.

To obtain and retain the right to use this work, you incur the cost of attributing the work to me. Your nominal cost might accrue as a benefit that mitigates my suffering or saves my life.
<!-- === OK_EDIT: path-sync hunterhogan === -->
