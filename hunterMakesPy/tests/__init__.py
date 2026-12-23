"""Test the hunterMakesPy package, and share its assertion helpers with other packages.

Other packages import the assertion helpers from here:

```python
from hunterMakesPy.tests import assert_array_equal, assertEqualTo
```

Test package organization (in hunterMakesPy/tests/):
- conftest.py: Fixtures: working directories with a given `pyproject.toml`, Python files written from source, a distribution
  and a namespace package that only one test can import, and isolated copies of samples that a target mutates
- conftestAnnex.py: Assertion helpers, re-exported here; assertion rewriting is registered before the import, so their plain
  `assert` statements report their operands
- dataSamples/: Samples whose meaning does not depend on a test, named by content
- test___init__.py: The identifiers that the package re-exports
- test__theSSOT.py: The settings of this package
- test_conftestAnnex.py: The assertion helpers' comparisons, messages, and strict array comparisons
- test_coping.py: Package identity, location, and default file extension, and `raiseIfNone`
- test_dataStructures.py: Run-length encoding, whitespace removal, string extraction, and merging mappings of lists
- test_kitFilesystem.py: Writing and appending text, writing Python source, creating directories, and importing identifiers
- test_parseParameters.py: Worker counts, integer validation, and interpreting strings as `True`, `False`, or `None`
- test_semiotics.py: Semantic constants and ANSI color sequences
- test_theTypes.py: Runtime behavior of `CallableFunction`, the type aliases, the keys of `Parameters_writePython`, and the bounds
  of the type variables
"""
from __future__ import annotations

import pytest

# ruff: ignore[non-empty-init-module]
pytest.register_assert_rewrite('hunterMakesPy.tests.conftestAnnex')

# isort: split
# ruff: ignore[module-import-not-at-top-of-file]
from hunterMakesPy.tests.conftestAnnex import (
	assert_allclose as assert_allclose, assert_approx as assert_approx, assert_array_equal as assert_array_equal,
	assertEqualTo as assertEqualTo, messageTestFailure as messageTestFailure, messageTestFailure_ndarray as messageTestFailure_ndarray)
