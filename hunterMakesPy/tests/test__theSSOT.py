"""Expected values come from the docstring of `PackageSettings`, applied to this package in the test environment, where `hunterMakesPy` is installed and is not stubs-only."""
from __future__ import annotations

from hunterMakesPy._theSSOT import settingsPackage
from hunterMakesPy.tests import assertEqualTo
import importlib.resources

def test_settingsPackage() -> None:
	assertEqualTo(
		(settingsPackage.identifierPackage, settingsPackage.pathPackage, settingsPackage.fileExtension)
		, ('hunterMakesPy', importlib.resources.files('hunterMakesPy'), '.py')
		, 'settingsPackage'
	)
