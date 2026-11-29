"""Expected values and exceptions come from the targets' docstrings unless a test's docstring names another basis."""
from __future__ import annotations

from hunterMakesPy import PackageSettings, raiseIfNone
from hunterMakesPy.coping import _getFileExtension, _getIdentifierPackage, _getPathPackage
from hunterMakesPy.tests import assertEqualTo
from hunterMakesPy.tests.dataSamples.arrays import arrayRange
from hunterMakesPy.tests.dataSamples.messages import messageHostMissing
from hunterMakesPy.tests.dataSamples.packages import (
	boxOfIdentifiersDistributionInstalled, boxOfIdentifiersPackageAbsent, lookupIdentifiersPackageInstalled)
from hunterMakesPy.tests.dataSamples.pyprojects import (
	tomlProjectMalformed, tomlProjectNamed, tomlProjectNameEmpty, tomlProjectNameless, tomlProjectStubsOnly)
from itertools import repeat
from pathlib import Path
import importlib.resources
import pytest
import re as regex

@pytest.mark.parametrize('identifierPackageFALLBACK, expected', (
	*zip(boxOfIdentifiersPackageAbsent, repeat('cobraPy')),
	*zip(boxOfIdentifiersDistributionInstalled, boxOfIdentifiersDistributionInstalled, strict=True),
))
@pytest.mark.parametrize('pathWorkingDirectory', [tomlProjectNamed], indirect=True, ids=['tomlProjectNamed'])
def test_getIdentifierPackage(pathWorkingDirectory: Path, identifierPackageFALLBACK: str, expected: str) -> None:
	"""Reference: the `project.name` that `tomlProjectNamed` states, or, for `boxOfIdentifiersDistributionInstalled`, the metadata `Name` that its docstring states."""
	assertEqualTo(_getIdentifierPackage(identifierPackageFALLBACK), expected, _getIdentifierPackage.__name__, identifierPackageFALLBACK, pathWorkingDirectory=pathWorkingDirectory)

@pytest.mark.parametrize('identifierPackageFALLBACK', (*boxOfIdentifiersPackageAbsent, *boxOfIdentifiersDistributionInstalled))
@pytest.mark.parametrize('pathWorkingDirectory', (
	pytest.param(None, id='pyprojectAbsent'),
	pytest.param(tomlProjectMalformed, id='tomlProjectMalformed'),
	pytest.param(tomlProjectNameEmpty, id='tomlProjectNameEmpty'),
	pytest.param(tomlProjectNameless, id='tomlProjectNameless'),
), indirect=True)
def test_getIdentifierPackageFallback(pathWorkingDirectory: Path, identifierPackageFALLBACK: str) -> None:
	assertEqualTo(_getIdentifierPackage(identifierPackageFALLBACK), identifierPackageFALLBACK, _getIdentifierPackage.__name__, identifierPackageFALLBACK, pathWorkingDirectory=pathWorkingDirectory)

@pytest.mark.parametrize('identifierPackage', lookupIdentifiersPackageInstalled.values(), ids=lookupIdentifiersPackageInstalled.keys())
def test_getPathPackage(identifierPackage: str) -> None:
	assertEqualTo(_getPathPackage(identifierPackage), importlib.resources.files(identifierPackage), _getPathPackage.__name__, identifierPackage)

@pytest.mark.parametrize('identifierPackage', (
	pytest.param('hunterMakesPy.noSuchModule', id='hunterMakesPyNoSuchModule'),
	'noSuchPackage13',
	pytest.param('noSuchParent.child', id='noSuchParentChild'),
))
@pytest.mark.parametrize('pathWorkingDirectory', [None], indirect=True, ids=['pyprojectAbsent'])
def test_getPathPackageWorkingDirectory(pathWorkingDirectory: Path, identifierPackage: str) -> None:
	"""Reference: `importlib.util.find_spec` finds no module, so the location is the working directory."""
	assertEqualTo(_getPathPackage(identifierPackage), pathWorkingDirectory, _getPathPackage.__name__, identifierPackage)

@pytest.mark.parametrize('identifierPackage', [pytest.param('cobraPy-stubs', id='cobraPyStubs')])
@pytest.mark.parametrize('pathWorkingDirectory', [tomlProjectStubsOnly], indirect=True, ids=['tomlProjectStubsOnly'])
def test_getFileExtension(pathWorkingDirectory: Path, identifierPackage: str) -> None:
	"""Reference: the `project.name` and `project.classifiers` that `tomlProjectStubsOnly` states."""
	assertEqualTo(_getFileExtension(identifierPackage), '.pyi', _getFileExtension.__name__, identifierPackage, pathWorkingDirectory=pathWorkingDirectory)

@pytest.mark.parametrize('identifierPackage', (*boxOfIdentifiersPackageAbsent, *boxOfIdentifiersDistributionInstalled, 'cobraPy'))
@pytest.mark.parametrize('pathWorkingDirectory', (
	pytest.param(None, id='pyprojectAbsent'),
	pytest.param(tomlProjectMalformed, id='tomlProjectMalformed'),
	pytest.param(tomlProjectNameEmpty, id='tomlProjectNameEmpty'),
	pytest.param(tomlProjectNamed, id='tomlProjectNamed'),
	pytest.param(tomlProjectNameless, id='tomlProjectNameless'),
	pytest.param(tomlProjectStubsOnly, id='tomlProjectStubsOnly'),
), indirect=True)
def test_getFileExtensionDefault(pathWorkingDirectory: Path, identifierPackage: str) -> None:
	"""`cobraPy` is the `project.name` of `tomlProjectNamed`, which states no classifiers; `tomlProjectStubsOnly` names `cobraPy-stubs`. No distribution in `boxOfIdentifiersDistributionInstalled` is stubs-only."""
	assertEqualTo(_getFileExtension(identifierPackage), '.py', _getFileExtension.__name__, identifierPackage, pathWorkingDirectory=pathWorkingDirectory)

@pytest.mark.parametrize('fileExtension', (
	pytest.param('.py', id='py'),
	pytest.param('.pyi', id='pyi'),
	pytest.param('.pyx', id='pyx'),
))
@pytest.mark.parametrize('pathPackage', (
	pytest.param(Path('C:/fibonacci/path'), id='pathWindowsAbsolute'),
	pytest.param(Path('relative/north'), id='pathRelative'),
	pytest.param(Path('/usr/local/lib/prime'), id='pathRootAbsolute'),
))
@pytest.mark.parametrize('identifierPackage', boxOfIdentifiersPackageAbsent)
@pytest.mark.parametrize('identifierPackageFALLBACK', boxOfIdentifiersPackageAbsent)
@pytest.mark.parametrize('pathWorkingDirectory', (
	pytest.param(None, id='pyprojectAbsent'),
	pytest.param(tomlProjectMalformed, id='tomlProjectMalformed'),
	pytest.param(tomlProjectNameEmpty, id='tomlProjectNameEmpty'),
	pytest.param(tomlProjectNamed, id='tomlProjectNamed'),
	pytest.param(tomlProjectNameless, id='tomlProjectNameless'),
), indirect=True)
def test_PackageSettings(pathWorkingDirectory: Path, identifierPackageFALLBACK: str, pathPackage: Path, identifierPackage: str, fileExtension: str) -> None:
	packageSettings: PackageSettings = PackageSettings(identifierPackageFALLBACK, pathPackage=pathPackage, identifierPackage=identifierPackage, fileExtension=fileExtension)
	assertEqualTo(
		(packageSettings.identifierPackage, packageSettings.pathPackage, packageSettings.fileExtension)
		, (identifierPackage, pathPackage, fileExtension)
		, PackageSettings.__name__, identifierPackageFALLBACK, pathPackage=pathPackage, identifierPackage=identifierPackage, fileExtension=fileExtension
	)

@pytest.mark.parametrize('identifierPackageFALLBACK', lookupIdentifiersPackageInstalled.values(), ids=lookupIdentifiersPackageInstalled.keys())
@pytest.mark.parametrize('pathWorkingDirectory', [None], indirect=True, ids=['pyprojectAbsent'])
def test_PackageSettingsDiscovery(pathWorkingDirectory: Path, identifierPackageFALLBACK: str) -> None:
	packageSettings: PackageSettings = PackageSettings(identifierPackageFALLBACK)
	assertEqualTo(
		(packageSettings.identifierPackage, packageSettings.pathPackage, packageSettings.fileExtension)
		, (identifierPackageFALLBACK, importlib.resources.files(identifierPackageFALLBACK), '.py')
		, PackageSettings.__name__, identifierPackageFALLBACK, pathWorkingDirectory=pathWorkingDirectory
	)

@pytest.mark.parametrize('identifierPackageFALLBACK', (pytest.param('', id='stringEmpty'), *boxOfIdentifiersPackageAbsent))
@pytest.mark.parametrize('pathWorkingDirectory', [tomlProjectStubsOnly], indirect=True, ids=['tomlProjectStubsOnly'])
def test_PackageSettingsStubsOnly(pathWorkingDirectory: Path, identifierPackageFALLBACK: str) -> None:
	"""Reference: `tomlProjectStubsOnly` names `cobraPy-stubs`, which Python cannot import, so the location is the working directory."""
	packageSettings: PackageSettings = PackageSettings(identifierPackageFALLBACK)
	assertEqualTo(
		(packageSettings.identifierPackage, packageSettings.pathPackage, packageSettings.fileExtension)
		, ('cobraPy-stubs', pathWorkingDirectory, '.pyi')
		, PackageSettings.__name__, identifierPackageFALLBACK, pathWorkingDirectory=pathWorkingDirectory
	)

@pytest.mark.parametrize('errorMessage', (
	pytest.param(None, id='errorMessageNone'),
	pytest.param(messageHostMissing, id='messageHostMissing'),
))
@pytest.mark.parametrize('expression', (
	pytest.param(0, id='zero'),
	pytest.param(13, id='prime13'),
	pytest.param('', id='stringEmpty'),
	pytest.param('NE', id='stringNE'),
	pytest.param(False, id='false'),
	pytest.param([], id='listEmpty'),
	pytest.param(arrayRange, id='arrayRange'),
))
def test_raiseIfNone(expression: object, errorMessage: str | None) -> None:
	assert raiseIfNone(expression, errorMessage) is expression, f'{raiseIfNone.__name__}({expression!r}, {errorMessage!r}) did not return {expression!r}.'

@pytest.mark.parametrize('errorMessage, expected', (
	pytest.param(None, (messageRaiseIfNoneDEFAULT := 'A function unexpectedly returned `None`. Hint: look at the traceback immediately before `raiseIfNone`.'), id='errorMessageNone'),
	pytest.param('', messageRaiseIfNoneDEFAULT, id='errorMessageEmpty'),
	pytest.param(messageHostMissing, messageHostMissing, id='messageHostMissing'),
))
def test_raiseIfNoneError(errorMessage: str | None, expected: str) -> None:
	"""`errorMessageEmpty` is an accepted recording: an empty `errorMessage` selects the default message."""
	with pytest.raises(ValueError, match=f'^{regex.escape(expected)}$'):
		raiseIfNone(None, errorMessage)
