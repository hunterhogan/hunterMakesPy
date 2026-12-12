"""Import Python identifiers and write or append text to files.

(AI generated docstring)

You can use this module to import `identifier` values from logical module paths or Python files,
create parent directories for output paths, append text to files, and write text or formatted Python
source to files and text streams. The function `writePython` removes unused imports, formats the
source with `ruff`, and sorts imports with `isort` before the destination receives the final text.

Contents
--------
Functions
	appendStringToHere
		Append `this` to `pathFilename` without changing existing text.
	importLogicalPath2Identifier
		Import `identifier` from the module named by `logicalPathModule`.
	importPathFilename2Identifier
		Import `identifier` from the Python file at `pathFilename`.
	makeDirectorySafely
		Create parent directories for `pathFilename` when `pathFilename` is a filesystem path.
	writePython
		Format `pythonSource` and write `pythonSource` to `pathFilename`.
	writeStringToHere
		Write `this` to `pathFilename`.

Variables
	settings_isortDEFAULT
		Settings dictionary for Python import sorting.
	settings_ruffDEFAULT
		Settings for `ruff format`.
"""
from __future__ import annotations

from io import IOBase, TextIOBase
from isort import code as isort_code
from pathlib import Path, PurePath
from ruff import find_ruff_bin
from typing import overload, TYPE_CHECKING
import contextlib
import importlib
import importlib.util
#=SIN= `subprocess`: Ruff has a command line but no Python API.
# ruff: ignore[suspicious-subprocess-import]
import subprocess

if TYPE_CHECKING:
	from hunterMakesPy import identifierDotAttribute
	from importlib.machinery import ModuleSpec
	from os import PathLike
	from types import ModuleType
	from typing import Any

def appendStringToHere(this: str, pathFilename: PathLike[Any] | PurePath) -> Path:
	"""Append `this` to the UTF-8 file at `pathFilename`.

	(AI generated docstring)

	You can use this function to add text to the end of a file while preserving existing text. This
	function creates missing parent directories when possible and creates the file when needed.
	This function returns the destination path after writing and closing the file.

	Parameters
	----------
	this : str
		The text to append. This function does not add a separator or trailing newline.
	pathFilename : PathLike[Any] | PurePath
		The destination file path. This function accepts a filesystem path rather than an open stream.

	Returns
	-------
	destinationAppended : Path
		The destination path as a `Path`, without resolving the path to an absolute path.

	See Also
	--------
	`writeStringToHere`
		Replace a file's contents or write to an open text stream.

	File Appending
	--------------
	The file receives `this` as UTF-8 text at the end of the existing text. Newline characters in
	`this` are written without translation, so a line feed remains a line feed on every operating
	system.
	A failure to create a parent directory is silent, but a failure to open or write the file
	raises the corresponding `OSError`.
	"""
	pathFilename = Path(pathFilename)
	makeDirectorySafely(pathFilename)
	with pathFilename.open(encoding='utf-8', mode='a', newline='') as streamAppend:
		writeStringToHere(this, streamAppend)
	return pathFilename

def importLogicalPath2Identifier(logicalPathModule: identifierDotAttribute, identifier: str, packageIdentifierIfRelative: str | None = None) -> Any:
	"""Import `identifier` from the module named by `logicalPathModule`.

	You can use this function to resolve a function, class, or other attribute from a module path
	string. This function imports `logicalPathModule` with `importlib.import_module` [1] and returns
	the attribute selected by `identifier`.

	Parameters
	----------
	logicalPathModule : identifierDotAttribute
		The logical module path in dot notation.
	identifier : str
		The attribute name to retrieve from the imported module.
	packageIdentifierIfRelative : str | None = None
		The package name that anchors a relative `logicalPathModule`, such as `'.kitFilesystem'`.
		`None` means that `logicalPathModule` is interpreted as an absolute import.

	Returns
	-------
	identifierImported : Any
		The attribute retrieved from the imported module.

	See Also
	--------
	`importPathFilename2Identifier`
		Import `identifier` from a Python file instead of from a logical module path.

	Examples
	--------
	The `mapFolding` package retrieves a dataclass from a logical module path.

		```python
		from hunterMakesPy.kitFilesystem import importLogicalPath2Identifier

		dataclass: type = importLogicalPath2Identifier(logicalPathDataclass, identifierDataclass)
		```

	References
	----------
	[1] importlib.import_module - Python documentation
		https://docs.python.org/3/library/importlib.html#importlib.import_module
	"""
	moduleImported: ModuleType = importlib.import_module(logicalPathModule, packageIdentifierIfRelative)
	return getattr(moduleImported, identifier)

def importPathFilename2Identifier(pathFilename: PathLike[Any] | PurePath, identifier: str, moduleIdentifier: str | None = None) -> Any:
	#ruff: ignore[extraneous-docstring-exception]
	"""Import `identifier` from the Python file at `pathFilename`.

	(AI generated docstring)

	You can use this function to load a Python source file as a module and retrieve a named attribute
	from that module. The file does not need to be part of an installed package.

	Parameters
	----------
	pathFilename : PathLike[Any] | PurePath
		The filesystem path of the Python source file.
	identifier : str
		The attribute name to retrieve from the loaded module.
	moduleIdentifier : str = pathFilename.stem
		The module name to assign during loading. `None` and empty text use the filename of
		`pathFilename` without the suffix.

	Returns
	-------
	identifierImported : Any
		The attribute retrieved from the loaded module.

	Raises
	------
	ImportError
		Raised when Python cannot create a module loader for `pathFilename`, such as when the filename
		suffix is not a Python source suffix like `.py`.
	FileNotFoundError
		Raised when the loader cannot read `pathFilename`.
	AttributeError
		Raised when the loaded module does not define `identifier`.

	See Also
	--------
	`importLogicalPath2Identifier`
		Import `identifier` from a logical module path instead of from a Python file.

	Module Execution
	----------------
	Each call executes the top-level code in `pathFilename` again and creates a new module object.
	This function does not add the module to `sys.modules`, so a later Python keyword `import` with
	the same module name does not find the loaded module. Exceptions raised by the top-level code in
	`pathFilename` propagate to the caller.

	Examples
	--------
	The `astToolFactory` package retrieves a parsing function from a Python file in the CPython
	source tree.

		```python
		from hunterMakesPy.kitFilesystem import importPathFilename2Identifier

		asdl_parse: Callable[[str], asdlParsedProtocol] = importPathFilename2Identifier(
			path_asdl / filename_asdlDOTpy, 'parse')
		```
	"""
	pathFilename = Path(pathFilename)

	importlibSpecification: ModuleSpec | None = importlib.util.spec_from_file_location(moduleIdentifier or pathFilename.stem, pathFilename)
	if importlibSpecification is None or importlibSpecification.loader is None:
		message: str = f"I received\n\t`{pathFilename = }`,\n\t`{identifier = }`, and\n\t`{moduleIdentifier = }`.\n\tAfter loading, \n\t`importlibSpecification` {'is `None`' if importlibSpecification is None else 'has a value'} and\n\t`importlibSpecification.loader` is unknown."
		raise ImportError(message)

	moduleImported_jk_hahaha: ModuleType = importlib.util.module_from_spec(importlibSpecification)
	importlibSpecification.loader.exec_module(moduleImported_jk_hahaha)
	return getattr(moduleImported_jk_hahaha, identifier)

def makeDirectorySafely(pathFilename: Any) -> None:
	"""Create parent directories for `pathFilename` when `pathFilename` is a filesystem path.

	(AI generated docstring)

	You can use this function to prepare an output location before a later write operation. You can
	pass a path or an open stream; an open stream does not need a directory, so nothing happens. A
	failure to create a directory is silent: the later write operation reports any problem with the
	output location.

	Parameters
	----------
	pathFilename : Any
		The target path or open stream. When `pathFilename` is not an `IOBase` instance, the
		function creates the parent directory of `pathFilename` and every missing ancestor
		directory. The function does not create `pathFilename` itself.

	Examples
	--------
	The `hunterHearsPy` package prepares the directory for a WAV file before writing audio data.

		```python
		from hunterMakesPy.kitFilesystem import makeDirectorySafely

		makeDirectorySafely(pathFilename)
		soundfile.write(file=pathFilename, data=audioData, samplerate=sampleRate, subtype=subtype
			, format='WAV')
		```
	"""
	if not isinstance(pathFilename, IOBase):
		with contextlib.suppress(OSError):
			Path(pathFilename).parent.mkdir(parents=True, exist_ok=True)

settings_isortDEFAULT: dict[str, bool | int | str | list[str]] = {
	"combine_as_imports": True
	, "force_alphabetical_sort_within_sections": True
	, "from_first": True
	, "honor_noqa": True
	, "indent": "\t"
	, "line_length": 140
	, "lines_after_imports": 1
	, "lines_between_types": 0
	, "multi_line_output": 4
	, "no_sections": True
	, "use_parentheses": True
}
"""Settings dictionary for Python import sorting.

You can read this dictionary to see the keyword arguments that `writePython` passes to `isort`.
Changes to this dictionary affect every later call to `writePython` in the same process.
"""

settings_ruffDEFAULT: tuple[str, ...] = (
	'--config=line-length = 140'
	, '--config=format = {docstring-code-format = false, indent-style = "tab", line-ending = "lf", nested-string-quote-style = "preferred", quote-style = "single", skip-magic-trailing-comma = true}'
)
"""Settings for `ruff format`.

(AI generated docstring)

You can read this `tuple` to see the command-line arguments that `writePython` passes to `ruff format`.
`docstring-code-format` is `false` because `ruff` would indent the examples in a tab-indented docstring
with spaces.
"""

def _runRuff(pythonSource: str, *arguments: str) -> str:
	return subprocess.run([find_ruff_bin(), *arguments, '--quiet', '-']
		, check=True, input=pythonSource.encode(), stdout=subprocess.PIPE).stdout.decode()

@overload
def writePython(pythonSource: str, pathFilename: PathLike[Any] | PurePath, *, keepImportsUnused: bool = False) -> Path: ...
@overload
def writePython(pythonSource: str, pathFilename: TextIOBase, *, keepImportsUnused: bool = False) -> TextIOBase: ...
def writePython(pythonSource: str, pathFilename: PathLike[Any] | PurePath | TextIOBase, *, keepImportsUnused: bool = False) -> Path | TextIOBase:
	#ruff: ignore[extraneous-docstring-exception]
	"""Format and write Python source code to a file or text stream.

	(AI generated docstring)

	You can use this function to give generated Python source a consistent format. `ruff` removes unused imports and formats the source, `isort` sorts the imports, and
	`pathFilename` receives source code with at most one blank line in a row and exactly one line feed
	at the end.

	Parameters
	----------
	pythonSource : str
		The Python source code to format and write.
	pathFilename : PathLike[Any] | PurePath | TextIOBase
		The target destination. `pathFilename` can be a filesystem path or an open text stream.
	keepImportsUnused : bool = False
		Whether to keep every import. Use `True` for a module that imports an object only so that
		something else can find the object, such as a pytest fixture.

	Returns
	-------
	destinationWritten : Path | TextIOBase
		The file path, as a `Path`, or the text stream that received the formatted source code.

	Raises
	------
	subprocess.CalledProcessError
		Raised when `pythonSource` is not valid Python. `ruff` describes the error on the standard error
		stream, and the destination does not change.

	See Also
	--------
	`settings_isortDEFAULT`
		Inspect the settings for sorting imports.
	`settings_ruffDEFAULT`
		Inspect the settings for `ruff format`.
	`writeStringToHere`
		Write text to the same destination types without Python-source formatting.

	Imports That Remain
	-------------------
	An unused import remains in a file named `__init__.py`, in a Python keyword `try` statement that
	handles `ImportError`, and in the form `import X as X` or `from package import X as X`, because other
	code can depend on the import.

	File Replacement
	----------------
	A path destination receives the same treatment as in `writeStringToHere`: this function
	creates missing parent directories and replaces any existing file.

	Examples
	--------
	The `astToolkit` package writes the source code of an `ast.Module`.

		```python
		from hunterMakesPy.kitFilesystem import writePython

		pythonSource: str = ast.unparse(astModule)
		writePython(pythonSource, pathFilename)
		```
	"""
	pathFilenameRuff: Path = Path('textStream.py')
	if not isinstance(pathFilename, TextIOBase):
		pathFilenameRuff = Path(pathFilename)
	rulesRuff: str = '--select=E303,F401'
	if keepImportsUnused:
		rulesRuff = '--select=E303'

	pythonSource = _runRuff(pythonSource, 'format', *settings_ruffDEFAULT, f"--stdin-filename={pathFilenameRuff}")
	# `E303` permits only one blank line in a row if the filename has the suffix `.pyi`.
	pythonSource = _runRuff(pythonSource, 'check', '--isolated', '--preview', '--fix-only', rulesRuff
		, f"--stdin-filename={pathFilenameRuff.with_suffix('.pyi')}")

	settings_isort: dict[str, Any] = settings_isortDEFAULT
	return writeStringToHere(isort_code(pythonSource.lstrip('\n'), **settings_isort), pathFilename)

@overload
def writeStringToHere(this: str, pathFilename: PathLike[Any] | PurePath) -> Path: ...
@overload
def writeStringToHere(this: str, pathFilename: TextIOBase) -> TextIOBase: ...
def writeStringToHere(this: str, pathFilename: PathLike[Any] | PurePath | TextIOBase) -> Path | TextIOBase:
	"""Write `this` to `pathFilename`.

	(AI generated docstring)

	You can use this function to send text to a filesystem path or an open text stream. When
	`pathFilename` is a path, this function creates missing parent directories and writes `this` as
	UTF-8 text. When `pathFilename` is an open text stream, this function writes `this` at the current
	position of the stream and flushes the stream; the stream remains open.

	Parameters
	----------
	this : str
		The string content to write.
	pathFilename : PathLike[Any] | PurePath | TextIOBase
		The target destination. `pathFilename` can be a filesystem path or an open text stream.

	Returns
	-------
	destinationWritten : Path | TextIOBase
		The file path, as a `Path`, or the text stream that received `this`.

	See Also
	--------
	`appendStringToHere`
		Add text to the end of a file instead of replacing the file.
	`writePython`
		Format Python source before writing to the destination.

	File Replacement
	----------------
	A path destination replaces any existing file. Newline characters in `this` are written without
	translation, so a line feed remains a line feed on every operating system. A failure to create a
	parent directory is silent, but a failure to write the file raises the corresponding `OSError`.

	Examples
	--------
	The `mapFolding` package writes a computed count to a file.

		```python
		from hunterMakesPy.kitFilesystem import writeStringToHere

		writeStringToHere(str(countTotal), pathFilename)
		```
	"""
	if isinstance(pathFilename, TextIOBase):
		pathFilename.write(str(this))
		pathFilename.flush()
	else:
		pathFilename = Path(pathFilename)
		makeDirectorySafely(pathFilename)
		pathFilename.write_text(str(this), encoding='utf-8', newline='')
	return pathFilename
