"""Package configuration and defensive programming utilities for Python projects.

(AI generated docstring)

Contents
--------
Functions
	raiseIfNone
		Return the value of an expression, or raise `ValueError` if the value is `None`.

Classes
	PackageSettings
		Store the identifier, the installation path, and the default file extension of a package.
"""
from __future__ import annotations

from importlib.metadata import metadata, PackageNotFoundError
from importlib.util import find_spec
from operator import truth
from pathlib import Path
from typing import TYPE_CHECKING
import contextlib
import dataclasses
import tomllib

if TYPE_CHECKING:
	from importlib.machinery import ModuleSpec
	from typing import Any

def _getIdentifierPackage(identifierPackageFALLBACK: str) -> str:
	"""Get the name of the package as packaging fixed it.

	(AI generated docstring)

	Packaging fixes the name of a package: the build copies `project.name` from `pyproject.toml` into the
	metadata of the distribution, and installation does not change it. If a distribution named
	`identifierPackageFALLBACK` is installed, the name is its metadata `Name`, so a `pyproject.toml` in the
	current working directory cannot change it. If not, as in a source checkout that is not installed, the
	name is `project.name` from the `pyproject.toml` in the current working directory, or else
	`identifierPackageFALLBACK`.
	"""
	identifierPackage: str = identifierPackageFALLBACK
	with contextlib.suppress(OSError, tomllib.TOMLDecodeError, KeyError):
		identifierPackage = tomllib.loads(Path('pyproject.toml').read_text(encoding='utf-8'))['project']['name'] or identifierPackageFALLBACK
	with contextlib.suppress(PackageNotFoundError, ValueError):
		identifierPackage = metadata(identifierPackageFALLBACK)['Name']
	return identifierPackage

def _getPathPackage(identifierPackage: str) -> Path:
	"""Return the root directory of the installed package.

	(AI generated docstring)

	Installation fixes where Python imports a package from, and `importlib.util.find_spec` reports that
	location. A namespace package, which has no `__init__.py`, can have more than one directory:
	return the first. If `identifierPackage` names a module in a file, return the directory of the
	file. If Python cannot find `identifierPackage`, or if it has no location because it is a built-in
	module, such as `sys`, or a frozen module, return the current working directory.
	"""
	pathPackage: Path = Path.cwd()
	with contextlib.suppress(ModuleNotFoundError, ValueError):
		moduleSpecification: ModuleSpec | None = find_spec(identifierPackage)
		if moduleSpecification and bool(moduleSpecification.submodule_search_locations):
			pathPackage = Path(moduleSpecification.submodule_search_locations[0])
		elif moduleSpecification and moduleSpecification.has_location and truth(moduleSpecification.origin):
			pathFilename: Path = Path(moduleSpecification.origin)  # ty: ignore[invalid-argument-type] https://github.com/astral-sh/ty/issues/5139
			if pathFilename.is_file():
				pathPackage = pathFilename.parent
			else:
				pathPackage = pathFilename
	return pathPackage

def _getFileExtension(identifierPackage: str) -> str:
	"""Get the default file extension that fits the package: '.pyi' for a stubs-only package, or else '.py'.

	(AI generated docstring)

	A package is stubs-only if its classifiers include 'Typing :: Stubs Only'. The classifiers come from the
	metadata that packaging wrote for the installed distribution named `identifierPackage`. If no such
	distribution is installed, the classifiers come from the `pyproject.toml` in the current working
	directory, but only if its `project.name` is `identifierPackage`.
	"""
	boxOfClassifiers: list[str] = []
	with contextlib.suppress(OSError, tomllib.TOMLDecodeError, KeyError):
		project: dict[str, Any] = tomllib.loads(Path('pyproject.toml').read_text(encoding='utf-8'))['project']
		if project['name'] == identifierPackage:
			boxOfClassifiers = project['classifiers']
	with contextlib.suppress(PackageNotFoundError, ValueError):
		boxOfClassifiers = metadata(identifierPackage).get_all('Classifier', [])
	fileExtension: str = '.py'
	if 'Typing :: Stubs Only' in boxOfClassifiers:
		fileExtension = '.pyi'
	return fileExtension

@dataclasses.dataclass
class PackageSettings:
	"""Configuration container for Python package metadata and runtime settings.

	This `class` provides a simple way to store and access basic information about a Python package.
	It will automatically resolve the package identifier, the installation path, and the default file
	extension if they are not passed to the `class` constructor. Python `dataclasses` are easy to subtype
	and extend.

	Attributes
	----------
	identifierPackageFALLBACK : str = ''
		Identifier of the installed distribution whose metadata `Name` becomes `identifierPackage`,
		and the last fallback for `identifierPackage`. Used during initialization only.
	identifierPackage : str = _getIdentifierPackage(identifierPackageFALLBACK)
		Canonical name of the package, which packaging fixes. An explicit value takes precedence over the
		metadata `Name` of the installed distribution named `identifierPackageFALLBACK`, then `project.name`
		in the `pyproject.toml` of the current working directory, then `identifierPackageFALLBACK`.
	pathPackage : Path = _getPathPackage(identifierPackage)
		Absolute path to the installed package directory, which installation fixes. Automatically resolved
		from `identifierPackage` if not provided. If `identifierPackage` is empty, or if Python cannot
		find a package named `identifierPackage`, the path is the current working directory. An
		explicit path does not change, even if it is relative. `Path()` is the same as not providing a
		path.
	fileExtension : str = _getFileExtension(identifierPackage)
		Default file extension, such as for modules that a code generator writes. If not provided, '.pyi' if
		the classifiers of the package include 'Typing :: Stubs Only', and '.py' otherwise. Pass a value,
		such as '.py' or '.pyx', to choose another extension.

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
	pathPackage: Path = dataclasses.field(default_factory=Path)
	"""Absolute path to the installed package."""
	identifierPackage: str = ''
	"""Name of this package."""
	fileExtension: str = ''
	"""Default file extension for files."""

	def __post_init__(self, identifierPackageFALLBACK: str) -> None:
		"""Initialize computed fields after dataclass initialization."""
		self.identifierPackage = self.identifierPackage or _getIdentifierPackage(identifierPackageFALLBACK)
		if self.pathPackage == Path():
			self.pathPackage = _getPathPackage(self.identifierPackage)
		self.fileExtension = self.fileExtension or _getFileExtension(self.identifierPackage)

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
