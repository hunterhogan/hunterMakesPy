"""Expected values and exceptions come from the targets' docstrings unless a test's docstring names another basis."""
from __future__ import annotations

from collections import Counter
from hunterMakesPy import raiseIfNone
from hunterMakesPy.kitFilesystem import (
	appendStringToHere, importLogicalPath2Identifier, importPathFilename2Identifier, makeDirectorySafely, writePython, writeStringToHere)
from hunterMakesPy.kitFilesystemAnnex import settings_isortDEFAULT
from hunterMakesPy.tests import assertEqualTo
from hunterMakesPy.tests.dataSamples.pythonSource import (
	sourceImportsUnsorted, sourceImportsUnused, sourceImportsUnusedThirdParty, sourceImportsUsed, sourceLayoutLoose, sourceParametersTight,
	sourceParametersTightFormatSkip)
from hunterMakesPy.tests.dataSamples.text import textASCIIPrimes, textEastAsianCities, textGreekCities
from pathlib import PurePosixPath
from typing import TYPE_CHECKING
import io
import math
import os
import pytest

if TYPE_CHECKING:
	from hunterMakesPy import identifierDotAttribute
	from pathlib import Path, PurePath

markParametrizeTexts: pytest.MarkDecorator = pytest.mark.parametrize('this', (
	pytest.param(textASCIIPrimes, id='textASCIIPrimes'),
	pytest.param(textEastAsianCities, id='textEastAsianCities'),
	pytest.param(textGreekCities, id='textGreekCities'),
))

markParametrizeWritePython: pytest.MarkDecorator = pytest.mark.parametrize('pythonSource, keepImportsUnused, expected', (
	pytest.param(sourceImportsUnused, False, 'fibonacci = 13\n', id='sourceImportsUnused-False'),
	pytest.param(sourceImportsUnused, True
		, 'from __future__ import annotations\n\nimport math\nimport os\nimport sys\n\nfibonacci = 13\n', id='sourceImportsUnused-True'),
	pytest.param(sourceImportsUsed, False, (sourceImportsUsedFuture := (
		'from __future__ import annotations\n\nimport math\n\nprimeGCD = math.gcd(221, 323)\n'
	)), id='sourceImportsUsed-False'),
	pytest.param(sourceImportsUsed, True, sourceImportsUsedFuture, id='sourceImportsUsed-True'),
	pytest.param(sourceImportsUnusedThirdParty, False, 'fibonacci = 21\n', id='sourceImportsUnusedThirdParty-False'),
	pytest.param(sourceImportsUnusedThirdParty, True
		, 'from __future__ import annotations\n\nimport math\nimport numpy\n\nfibonacci = 21\n', id='sourceImportsUnusedThirdParty-True'),
	pytest.param(sourceImportsUnsorted, False, (sourceImportsSorted := (
		"from __future__ import annotations\n\nfrom pathlib import PurePosixPath\nimport collections\nimport math\n\n"
		"primes = collections.Counter([2, 3, 3, 5])\nnorth = PurePosixPath('north')\ntau = math.tau\n"
	)), id='sourceImportsUnsorted-False'),
	pytest.param(sourceImportsUnsorted, True, sourceImportsSorted, id='sourceImportsUnsorted-True'),
	pytest.param(sourceLayoutLoose, False, (sourceLayoutTight := (
		"north = \"\"\"N\n\n\n\n# ==== E\n\"\"\"\n\n"
		"def south():\n\t\"\"\"S.\n\n\tExamples\n\t\t```python\n\t\teast(1\n\t\t\t, 2)\n\t\t```\n\t\"\"\"\n\treturn 'S'\n\n"
		"indices = [10]\n"
	)), id='sourceLayoutLoose-False'),
	pytest.param(sourceLayoutLoose, True, sourceLayoutTight, id='sourceLayoutLoose-True'),
	pytest.param(sourceParametersTight, False, (sourceParametersSpaced := (
		'def south(east: int = 13, north: int = 17, west: int = 19, up=23) -> int:\n\treturn east\n'
	)), id='sourceParametersTight-False'),
	pytest.param(sourceParametersTight, True, sourceParametersSpaced, id='sourceParametersTight-True'),
	pytest.param(sourceParametersTightFormatSkip, False, (sourceParametersSpacedFormatSkip := (
		'def south(east: int = 13, north: int = 17, west: int = 19, up=23) -> int:  # fmt: skip\n\treturn east\n'
	)), id='sourceParametersTightFormatSkip-False'),
	pytest.param(sourceParametersTightFormatSkip, True, sourceParametersSpacedFormatSkip, id='sourceParametersTightFormatSkip-True'),
))
"""Reference: the docstring of `writePython`, and the documentation of Ruff and isort.

(AI generated docstring)

isort adds the `__future__` import only to source that still has an import (`append_only`).
`ruff format` also spaces the parameters in `sourceParametersTight`, so only
`sourceParametersTightFormatSkip` requires the rule `missing-whitespace-around-parameter-equals`.
"""

@markParametrizeTexts
def test_appendStringToHere(tmp_path: Path, this: str) -> None:
	pathFilename: Path = tmp_path / 'north' / 'east' / 'appended.txt'
	assertEqualTo(appendStringToHere(this, pathFilename), pathFilename, appendStringToHere.__name__, this, pathFilename)
	appendStringToHere(this, pathFilename)
	assertEqualTo(pathFilename.read_bytes(), (this + this).encode('utf-8'), appendStringToHere.__name__, this, pathFilename)

@pytest.mark.parametrize('logicalPathModule, identifier, packageIdentifierIfRelative, expected', (
	pytest.param('math', 'gcd', None, math.gcd, id='math-gcd-None'),
	pytest.param('os.path', 'join', None, os.path.join, id='osPath-join-None'),
	pytest.param('hunterMakesPy.coping', 'raiseIfNone', None, raiseIfNone, id='hunterMakesPyCoping-raiseIfNone-None'),
	pytest.param('.coping', 'raiseIfNone', 'hunterMakesPy', raiseIfNone, id='relativeCoping-raiseIfNone-hunterMakesPy'),
	pytest.param(
		'.kitFilesystem', 'settings_isortDEFAULT', 'hunterMakesPy', settings_isortDEFAULT
		, id='relativeKitFilesystem-settings_isortDEFAULT-hunterMakesPy'
	),
))
def test_importLogicalPath2Identifier(logicalPathModule: identifierDotAttribute, identifier: str, packageIdentifierIfRelative: str | None, expected: object) -> None:
	assert importLogicalPath2Identifier(logicalPathModule, identifier, packageIdentifierIfRelative) is expected, (
		f'{importLogicalPath2Identifier.__name__}({logicalPathModule!r}, {identifier!r}, {packageIdentifierIfRelative!r}) is not {expected!r}.')

@pytest.mark.parametrize('logicalPathModule, identifier, packageIdentifierIfRelative, expected, match', (
	pytest.param('hunterMakesPy.noSuchModule', 'raiseIfNone', None, ModuleNotFoundError, "No module named 'hunterMakesPy[.]noSuchModule'", id='moduleAbsent'),
	pytest.param('math', 'noSuchFunction', None, AttributeError, "has no attribute 'noSuchFunction'", id='identifierAbsent'),
	pytest.param('.noSuchModule', 'raiseIfNone', 'hunterMakesPy', ModuleNotFoundError, "No module named 'hunterMakesPy[.]noSuchModule'", id='relativeModuleAbsent'),
))
def test_importLogicalPath2IdentifierError(logicalPathModule: identifierDotAttribute, identifier: str, packageIdentifierIfRelative: str | None, expected: type[Exception], match: str) -> None:
	with pytest.raises(expected, match=match):
		importLogicalPath2Identifier(logicalPathModule, identifier, packageIdentifierIfRelative)

@pytest.mark.parametrize('moduleIdentifier', (
	pytest.param(None, id='moduleIdentifierNone'),
	pytest.param('moduleNorthEast', id='moduleNorthEast'),
))
@pytest.mark.parametrize('pathFilename, identifier, expected', (
	pytest.param(sourceImportsUnsorted, 'primes', Counter({2: 1, 3: 2, 5: 1}), id='sourceImportsUnsorted-primes'),
	pytest.param(sourceImportsUnsorted, 'north', PurePosixPath('north'), id='sourceImportsUnsorted-north'),
	pytest.param(sourceImportsUnsorted, 'tau', math.tau, id='sourceImportsUnsorted-tau'),
	pytest.param(sourceImportsUnused, 'fibonacci', 13, id='sourceImportsUnused-fibonacci'),
	pytest.param(sourceImportsUnusedThirdParty, 'fibonacci', 21, id='sourceImportsUnusedThirdParty-fibonacci'),
	pytest.param(sourceImportsUsed, 'primeGCD', 17, id='sourceImportsUsed-primeGCD'),
), indirect=['pathFilename'])
def test_importPathFilename2Identifier(pathFilename: Path, identifier: str, moduleIdentifier: str | None, expected: object) -> None:
	"""Reference: the value that each source binds to the identifier."""
	assertEqualTo(importPathFilename2Identifier(pathFilename, identifier, moduleIdentifier), expected, importPathFilename2Identifier.__name__, pathFilename, identifier, moduleIdentifier)

@pytest.mark.parametrize('pathFilename, identifier, expected, match', (
	pytest.param(sourceImportsUsed, 'noSuchIdentifier', AttributeError, "has no attribute 'noSuchIdentifier'", id='identifierAbsent'),
	pytest.param(None, 'primeGCD', FileNotFoundError, 'moduleSample[.]py', id='fileAbsent'),
), indirect=['pathFilename'])
def test_importPathFilename2IdentifierError(pathFilename: Path, identifier: str, expected: type[Exception], match: str) -> None:
	with pytest.raises(expected, match=match):
		importPathFilename2Identifier(pathFilename, identifier)

@pytest.mark.parametrize('pathFilename', (
	pytest.param(PurePosixPath('north/moduleSample.txt'), id='suffixTxt'),
	pytest.param(PurePosixPath('north/moduleSample'), id='suffixAbsent'),
))
def test_importPathFilename2IdentifierSuffixError(pathFilename: PurePath) -> None:
	with pytest.raises(ImportError, match='`importlibSpecification` is `None`'):
		importPathFilename2Identifier(pathFilename, 'primeGCD')

def test_makeDirectorySafely(tmp_path: Path) -> None:
	pathFilename: Path = tmp_path / 'north' / 'east' / 'south.txt'
	makeDirectorySafely(pathFilename)
	assertEqualTo((pathFilename.parent.is_dir(), pathFilename.exists()), (True, False), makeDirectorySafely.__name__, pathFilename)

def test_makeDirectorySafelyFailureSilent(tmp_path: Path) -> None:
	pathFilenameOccupied: Path = tmp_path / 'north'
	pathFilenameOccupied.write_text('NE', encoding='utf-8')
	makeDirectorySafely(pathFilenameOccupied / 'east' / 'south.txt')
	assertEqualTo(pathFilenameOccupied.read_text(encoding='utf-8'), 'NE', makeDirectorySafely.__name__, pathFilenameOccupied / 'east' / 'south.txt')

@pytest.mark.parametrize('pathFilename, expected', (
	pytest.param(io.BytesIO(b'NE'), b'NE', id='BytesIO'),
	pytest.param(io.StringIO('NE'), 'NE', id='StringIO'),
))
def test_makeDirectorySafelyStream(pathFilename: io.BytesIO | io.StringIO, expected: bytes | str) -> None:
	makeDirectorySafely(pathFilename)
	assertEqualTo(pathFilename.getvalue(), expected, makeDirectorySafely.__name__, pathFilename)

@markParametrizeWritePython
def test_writePython(tmp_path: Path, pythonSource: str, keepImportsUnused: bool, expected: str) -> None:
	pathFilename: Path = tmp_path / 'north' / 'moduleWritten.py'
	assertEqualTo(writePython(pythonSource, pathFilename, keepImportsUnused=keepImportsUnused), pathFilename, writePython.__name__, pythonSource, pathFilename, keepImportsUnused)
	assertEqualTo(pathFilename.read_bytes(), expected.encode('utf-8'), writePython.__name__, pythonSource, pathFilename, keepImportsUnused)

@markParametrizeWritePython
def test_writePythonStream(pythonSource: str, keepImportsUnused: bool, expected: str) -> None:
	streamText: io.StringIO = io.StringIO()
	assert writePython(pythonSource, streamText, keepImportsUnused=keepImportsUnused) is streamText, f'{writePython.__name__} did not return the stream it received.'
	assertEqualTo(streamText.getvalue(), expected, writePython.__name__, pythonSource, streamText, keepImportsUnused)

@pytest.mark.parametrize('keepImportsUnused, expected', (
	pytest.param(False, 'import math\n\n\ndef south():\n  return math.gcd(\n    221, 323\n  )\n', id='False'),
	pytest.param(True, 'import math\nimport os\n\n\ndef south():\n  return math.gcd(\n    221, 323\n  )\n', id='True'),
))
def test_writePythonSettings(tmp_path: Path, keepImportsUnused: bool, expected: str) -> None:
	"""Empty Ruff settings give the source the format of the package that receives it."""
	writeStringToHere('[tool.ruff]\nindent-width = 2\nline-length = 24\nlint.select = ["F"]\n', tmp_path / 'pyproject.toml')
	pythonSource: str = 'import math\nimport os\ndef south():\n\treturn math.gcd(221, 323)\n'
	assertEqualTo(writePython(pythonSource, tmp_path / 'north' / 'moduleWritten.py', keepImportsUnused=keepImportsUnused
		, settings_isort={'profile': 'black'}, settings_ruff=(), settings_ruffCheck=()).read_text(encoding='utf-8'), expected
		, writePython.__name__, pythonSource, keepImportsUnused)

def test_writePythonTypeChecking(tmp_path: Path) -> None:
	"""A `TYPE_CHECKING` block that has only unused imports does not remain."""
	pythonSource: str = 'from typing import TYPE_CHECKING\nif TYPE_CHECKING:\n\tfrom pathlib import Path\nfibonacci = 13\n'
	assertEqualTo(writePython(pythonSource, tmp_path / 'moduleWritten.py').read_text(encoding='utf-8'), 'fibonacci = 13\n', writePython.__name__, pythonSource)

def test_writePythonPackageInit(tmp_path: Path) -> None:
	assertEqualTo(writePython(sourceImportsUnused, tmp_path / '__init__.py').read_text(encoding='utf-8')
		, 'from __future__ import annotations\n\nimport math\nimport os\nimport sys\n\nfibonacci = 13\n', writePython.__name__, sourceImportsUnused)

@markParametrizeTexts
def test_writeStringToHere(tmp_path: Path, this: str) -> None:
	pathFilename: Path = tmp_path / 'north' / 'east' / 'written.txt'
	assertEqualTo(writeStringToHere(this, pathFilename), pathFilename, writeStringToHere.__name__, this, pathFilename)
	assertEqualTo(pathFilename.read_bytes(), this.encode('utf-8'), writeStringToHere.__name__, this, pathFilename)

@markParametrizeTexts
def test_writeStringToHereStream(this: str) -> None:
	streamText: io.StringIO = io.StringIO()
	assert writeStringToHere(this, streamText) is streamText, f'{writeStringToHere.__name__} did not return the stream it received.'
	assertEqualTo(streamText.getvalue(), this, writeStringToHere.__name__, this, streamText)
