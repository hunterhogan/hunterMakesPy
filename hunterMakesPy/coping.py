"""Package configuration and defensive programming utilities for Python projects."""
from __future__ import annotations

from importlib.util import find_spec
from pathlib import Path
from typing import TYPE_CHECKING
import contextlib
import dataclasses
import tomllib

if TYPE_CHECKING:
	from importlib.machinery import ModuleSpec

def _getIdentifierPackagePACKAGING(identifierPackageFALLBACK: str) -> str:
	"""Get package name from pyproject.toml or fallback to provided value."""
	identifierPackage: str = identifierPackageFALLBACK
	with contextlib.suppress(OSError, tomllib.TOMLDecodeError, KeyError):
		identifierPackage = tomllib.loads(Path('pyproject.toml').read_text(encoding='utf-8'))['project']['name'] or identifierPackageFALLBACK
	return identifierPackage

def _getPackageInstalled(identifierPackageFALLBACK: str) -> str:
	"""Return `identifierPackageFALLBACK` if it names an installed package that has a location, or else return ''.

	(AI generated docstring)
	"""
	identifierPackage: str = ''
	with contextlib.suppress(ModuleNotFoundError, ValueError):
		moduleSpecification: ModuleSpec | None = find_spec(identifierPackageFALLBACK)
		if moduleSpecification and moduleSpecification.origin:
			identifierPackage = identifierPackageFALLBACK
	return identifierPackage

def _getPathPackageINSTALLING(identifierPackage: str) -> Path:
	"""Return the root directory of the installed package."""
	pathPackage: Path = Path.cwd()
	with contextlib.suppress(ModuleNotFoundError):
		moduleSpecification: ModuleSpec | None = find_spec(identifierPackage)
		if moduleSpecification and moduleSpecification.origin:
			pathFilename: Path = Path(moduleSpecification.origin)
			if pathFilename.is_file():
				pathPackage = pathFilename.parent
			else:
				pathPackage = pathFilename
	return pathPackage

@dataclasses.dataclass
class PackageSettings:
	"""Configuration container for Python package metadata and runtime settings.

	This `class` provides a simple way to store and access basic information about a Python package,
	It will automatically resolve package identifiers and installation paths if they are not passed to
	the `class` constructor. Python `dataclasses` are easy to subtype and extend.

	Attributes
	----------
	identifierPackageFALLBACK : str = ''
		Package identifier used only during initialization: first if it names an installed package, and
		otherwise when discovery from `pyproject.toml` fails.
	identifierPackage : str = ''
		Canonical name of the package. An explicit value takes precedence over `identifierPackageFALLBACK`
		if it names an installed package, then `project.name` in `pyproject.toml` in the current working
		directory, then `identifierPackageFALLBACK`.
	pathPackage : Path = _getPathPackageINSTALLING(identifierPackage)
		Absolute path to the installed package directory. Automatically resolved from
		`identifierPackage` if not provided.
	fileExtension : str = '.py'
		Default file extension.

	Examples
	--------
	Automatic package discovery from development environment:

	```python
	settings = PackageSettings(identifierPackageFALLBACK='cobraPy')
	```

	Explicit configuration for specific deployment:

	```python
	settings = PackageSettings(
		identifierPackage='cobraPy',
		pathPackage=Path('/opt/tenEx/packages/cobraPy'),
		fileExtension='.pyx'
	)
	```
	"""

	identifierPackageFALLBACK: dataclasses.InitVar[str] = ''
	"""Fallback package identifier used during initialization only."""
	pathPackage: Path = dataclasses.field(default_factory=Path, metadata={'evaluateWhen': 'installing'})
	"""Absolute path to the installed package."""
	identifierPackage: str = dataclasses.field(default='', metadata={'evaluateWhen': 'packaging'})
	"""Name of this package."""
	fileExtension: str = dataclasses.field(default='.py', metadata={'evaluateWhen': 'installing'})
	"""Default file extension for files."""

	def __post_init__(self, identifierPackageFALLBACK: str) -> None:
		"""Initialize computed fields after dataclass initialization."""
		self.identifierPackage = (
			self.identifierPackage
			or _getPackageInstalled(identifierPackageFALLBACK)
			or _getIdentifierPackagePACKAGING(identifierPackageFALLBACK)
		)
		if self.pathPackage == Path() and self.identifierPackage:
			self.pathPackage = _getPathPackageINSTALLING(self.identifierPackage)

def raiseIfNone[TypeSansNone](expression: TypeSansNone | None, errorMessage: str | None = None) -> TypeSansNone:
	"""Convert the `expression` return annotation from '`cerPytainty | None`' to '`cerPytainty`' because `expression` cannot be `None`; `raise` an `Exception` if you're wrong.

	The Python interpreter evaluates `expression` to a value: think of a function call or an attribute access. You can use
	`raiseIfNone` for fail early defensive programming. I use it, however, to cure type-checker-nihilism: that's when "or `None`"
	return types cause your type checker to repeatedly say, "You can't do that because the value might be `None`."

	Parameters
	----------
	expression : TypeSansNone | None
		Python code with a return type that is a `union` of `None` and `TypeSansNone`, which is a stand-in for one or more other types.
	errorMessage : str | None = 'A function unexpectedly returned `None`. Hint: look at the traceback immediately before `raiseIfNone`.'
		Custom error message for the `ValueError` `Exception` if `expression` is `None`.

	Returns
	-------
	contentment : TypeSansNone
		The value returned by `expression`, but guaranteed to not be `None`.

	Raises
	------
	ValueError
		If the value returned by `expression` is `None`.

	Examples
	--------
	Basic usage with attribute access:
	```python
	annotation = raiseIfNone(ast_arg.annotation)
	```

	Function return value validation:
	```python
	def findFirstMatch(listItems: list[str], pattern: str) -> str | None:
		for item in listItems:
			if pattern in item:
				return item
		return None

	listFiles = ['document.txt', 'image.png', 'data.csv']
	filename = raiseIfNone(findFirstMatch(listFiles, '.txt'))
	```

	Dictionary value retrieval with custom message:
	```python
	configurationMapping = {'host': 'localhost', 'port': 8080}
	host = raiseIfNone(configurationMapping.get('host'),
					"Configuration must include 'host' setting")
	```

	Thanks
	------
	sobolevn, https://github.com/sobolevn, for the seed of this function. https://github.com/python/typing/discussions/1997#discussioncomment-13108399
	"""
	if expression is None:
		message: str = errorMessage or 'A function unexpectedly returned `None`. Hint: look at the traceback immediately before `raiseIfNone`.'
		raise ValueError(message)
	return expression
