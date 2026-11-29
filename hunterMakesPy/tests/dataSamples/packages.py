"""Package identifiers named by whether the test environment has the package installed."""
from __future__ import annotations

boxOfIdentifiersPackageAbsent: tuple[str, ...] = ('astToolkit', 'mapFolding')

boxOfIdentifiersDistributionInstalled: tuple[str, ...] = ('hunterMakesPy', 'numpy', 'pytest')
"""Identifiers of importable packages whose installed distribution has the identifier as its metadata `Name`.

(AI generated docstring)

`hunterMakesPy` is an editable installation, and `numpy` and `pytest` are installations from a wheel.
"""

lookupIdentifiersPackageInstalled: dict[str, str] = {
	'fractions': 'fractions',
	'hunterMakesPy': 'hunterMakesPy',
	'hunterMakesPyTests': 'hunterMakesPy.tests',
	'json': 'json',
}
