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
from hunterMakesPy.tests.dataSamples.text import textASCIIPrimes, textCompassNewlines, textEastAsianCities, textGreekCities
from pathlib import Path, PurePath, PurePosixPath
from typing import TYPE_CHECKING
import io
import math
import os
import pytest
import sys

if TYPE_CHECKING:
	from hunterMakesPy import CallableFunction, identifierDotAttribute, Parameters_writePython

markParametrizeTexts: pytest.MarkDecorator = pytest.mark.parametrize('this', (
	pytest.param(textASCIIPrimes, id='textASCIIPrimes'),
	pytest.param(textCompassNewlines, id='textCompassNewlines'),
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

@pytest.mark.parametrize('moduleIdentifier, expected', (
	pytest.param(None, 'moduleSample', id='moduleIdentifierNone'),
	pytest.param('', 'moduleSample', id='moduleIdentifierEmpty'),
	pytest.param('moduleNorthEast', 'moduleNorthEast', id='moduleNorthEast'),
))
@pytest.mark.parametrize('pathFilename', [sourceImportsUsed], indirect=True, ids=['sourceImportsUsed'])
def test_importPathFilename2IdentifierModule(pathFilename: Path, moduleIdentifier: str | None, expected: str) -> None:
	assertEqualTo(importPathFilename2Identifier(pathFilename, '__name__', moduleIdentifier), expected, importPathFilename2Identifier.__name__, pathFilename, '__name__', moduleIdentifier)
	assert expected not in sys.modules, f'{importPathFilename2Identifier.__name__} added {expected!r} to `sys.modules`.'

@pytest.mark.parametrize('pathFilename', [sourceImportsUnsorted], indirect=True, ids=['sourceImportsUnsorted'])
def test_importPathFilename2IdentifierExecution(pathFilename: Path) -> None:
	assert importPathFilename2Identifier(pathFilename, 'primes') is not importPathFilename2Identifier(pathFilename, 'primes'), (
		f'{importPathFilename2Identifier.__name__} did not execute the module again.')

@pytest.mark.parametrize('pathFilename, identifier, expected, match', (
	pytest.param(sourceImportsUsed, 'noSuchIdentifier', AttributeError, "has no attribute 'noSuchIdentifier'", id='identifierAbsent'),
	pytest.param(None, 'primeGCD', FileNotFoundError, 'moduleSample[.]py', id='fileAbsent'),
	pytest.param('primeRatio = 13 // 0\n', 'primeRatio', ZeroDivisionError, 'by zero', id='moduleRaises'),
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

@pytest.mark.parametrize('形PathFilename', (str, PurePath, Path))
def test_makeDirectorySafely(tmp_path: Path, 形PathFilename: type[str | PurePath]) -> None:
	pathFilename: Path = tmp_path / 'north' / 'east' / 'south.txt'
	makeDirectorySafely(形PathFilename(pathFilename))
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

@pytest.mark.parametrize('settings, expected', (
	pytest.param({}, "from __future__ import annotations\n\nfrom pathlib import Path\nimport math\n\ndef south(east: int = 13):\n\treturn math.gcd(east, 13), Path('NE')\n\nwest = 17\n", id='default'),
	pytest.param({'settings_isort': {'lines_after_imports': 1}}
		, "import math\nfrom pathlib import Path\n\ndef south(east: int = 13):\n\treturn math.gcd(east, 13), Path('NE')\n\nwest = 17\n", id='settings_isort'),
	pytest.param({'settings_ruff': ('--isolated', '--config=indent-width = 2')}
		, 'from __future__ import annotations\n\nfrom pathlib import Path\nimport math\n\ndef south(east: int = 13):\n  return math.gcd(east, 13), Path("NE")\n\nwest = 17\n', id='settings_ruff'),
	pytest.param({'settings_ruffCheck': ('--isolated', '--select=F401')}
		, "from __future__ import annotations\n\nfrom pathlib import Path\nimport math\n\ndef south(east: int = 13):\n\treturn math.gcd(east, 13), Path('NE')\n\n\nwest = 17\n", id='settings_ruffCheck'),
))
def test_writePythonSettingsOne(tmp_path: Path, settings: Parameters_writePython, expected: str) -> None:
	"""Each value replaces the whole default of one tool, and the other tools keep their defaults.

	(AI generated docstring)
	"""
	pythonSource: str = 'import os\nimport math\nfrom pathlib import Path\ndef south( east:int=13 ):\n    return math.gcd(east,13), Path("NE")\n\n\n\nwest = 17\n'
	assertEqualTo(writePython(pythonSource, tmp_path / 'moduleWritten.py', **settings).read_text(encoding='utf-8'), expected, writePython.__name__, pythonSource, **settings)

@pytest.mark.parametrize('pythonSource, expected', (
	pytest.param('import math as math\nimport os\n', 'from __future__ import annotations\n\nimport math as math\n', id='importAs'),
	pytest.param('from os import path\nfrom pathlib import Path as Path\n', 'from __future__ import annotations\n\nfrom pathlib import Path as Path\n', id='fromImportAs'),
	pytest.param(
		'import math\nimport os\ntry:\n\timport numpy\nexcept ImportError:\n\tnorth = 13\ntau = math.tau\n'
		, 'from __future__ import annotations\n\nimport math\n\ntry:\n\timport numpy\nexcept ImportError:\n\tnorth = 13\ntau = math.tau\n', id='tryImportError'
	),
))
def test_writePythonImportsRemain(tmp_path: Path, pythonSource: str, expected: str) -> None:
	assertEqualTo(writePython(pythonSource, tmp_path / 'moduleWritten.py').read_text(encoding='utf-8'), expected, writePython.__name__, pythonSource)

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

@pytest.mark.parametrize('function', (appendStringToHere, writeStringToHere))
@pytest.mark.parametrize('pathWorkingDirectory', [None], indirect=True, ids=['pyprojectAbsent'])
def test_stringToHerePathRelative(pathWorkingDirectory: Path, function: CallableFunction[[str, PurePath], Path]) -> None:
	destination: Path = function(textGreekCities, PurePath('north/written.txt'))
	assert isinstance(destination, Path), f'{function.__name__} returned a {type(destination).__name__}.'
	assertEqualTo(destination, Path('north/written.txt'), function.__name__, textGreekCities, PurePath('north/written.txt'))
	assertEqualTo((pathWorkingDirectory / 'north' / 'written.txt').read_bytes(), textGreekCities.encode('utf-8'), function.__name__, textGreekCities, PurePath('north/written.txt'))

@pytest.mark.parametrize('function', (appendStringToHere, writeStringToHere))
def test_stringToHereError(tmp_path: Path, function: CallableFunction[[str, PurePath], Path]) -> None:
	"""A file occupies the place of the parent directory, so neither the directory nor the destination can exist.

	(AI generated docstring)
	"""
	pathFilenameOccupied: Path = tmp_path / 'north'
	pathFilenameOccupied.write_text('NE', encoding='utf-8')
	with pytest.raises(OSError, match=r'south[.]txt'):
		function(textASCIIPrimes, pathFilenameOccupied / 'south.txt')

def test_writeStringToHereReplacement(tmp_path: Path) -> None:
	pathFilename: Path = tmp_path / 'written.txt'
	pathFilename.write_text(textGreekCities, encoding='utf-8')
	writeStringToHere('NE', pathFilename)
	assertEqualTo(pathFilename.read_bytes(), b'NE', writeStringToHere.__name__, 'NE', pathFilename)

def test_writeStringToHereStreamPosition() -> None:
	streamText: io.StringIO = io.StringIO('NESWSE')
	streamText.seek(2)
	writeStringToHere('NW', streamText)
	assertEqualTo(streamText.getvalue(), 'NENWSE', writeStringToHere.__name__, 'NW', streamText)

@markParametrizeTexts
def test_writeStringToHereStreamFlushed(this: str) -> None:
	streamBytes: io.BytesIO = io.BytesIO()
	streamText: io.TextIOWrapper = io.TextIOWrapper(streamBytes, encoding='utf-8', newline='')
	writeStringToHere(this, streamText)
	assert streamText.closed is False, f'{writeStringToHere.__name__} closed the stream it received.'
	assertEqualTo(streamBytes.getvalue(), this.encode('utf-8'), writeStringToHere.__name__, this, streamText)
