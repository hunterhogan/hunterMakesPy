"""I type, you type, we all `type` for `theTypes`.

(AI generated docstring)

You can use these type aliases, protocols, and type variables in annotations. The package
`hunterMakesPy` re-exports each of them.

Contents
--------
Type Aliases
	ConcurrencyLimit
		Specify a number of concurrent workers.
	identifierDotAttribute
		String representing a dotted attribute identifier.

Protocols
	CallableFunction
		Annotate a function that must have a name, in place of `Callable`.
	Ordinals
		Annotate a value that comparison operators can order.

Typed Dictionaries
	Parameters_writePython
		Annotate the optional keyword arguments of `kitFilesystem.writePython`.

Type Variables
	小于
		Type variable bound to `Ordinals`.
	文义
		Unbounded type variable.
	文件
		Type variable bound to `Hashable`.
"""
from __future__ import annotations

from collections.abc import Hashable
from typing import Protocol, runtime_checkable, TYPE_CHECKING, TypeVar
from typing_extensions import TypedDict

if TYPE_CHECKING:
	from typing import Self, TypeAlias
	from Z0Z_tools import DocstringSettings

identifierDotAttribute: TypeAlias = str
"""`str` (***str***ing) representing a dotted attribute identifier.

`TypeAlias` for a `str` `object` using dot notation to access an attribute, such as 'scipy.signal.windows'.
"""

ConcurrencyLimit: TypeAlias = bool | float | int | None
"""Specify a number of concurrent workers.

(AI generated docstring)

`hunterMakesPy.parseParameters.defineConcurrencyLimit` converts a `ConcurrencyLimit` to a worker
count. A `ConcurrencyLimit` can be a count of workers, a fraction of the CPUs, a count or fraction
of CPUs to reserve, `True` for one worker, or `False`, `None`, or zero for every CPU.
"""

class Ordinals(Protocol):
	"""Any Python `object` `type` that may be ordered before or after a comparable `object` `type` by comparison operators."""

	def __le__(self: Self, not_self_selfButSelfSelf_youKnow: Self, /) -> bool:
		"""Comparison by "***l***ess than or ***e***qual to"."""
		...

	def __lt__(self: Self, otherSelfWhichIsNotAnOxymoron: Self, /) -> bool:
		"""Comparison by "***l***ess ***t***han"."""
		...

小于 = TypeVar('小于', bound=Ordinals)
"""Type variable for a value that comparison operators can order, bound to `Ordinals`.

(AI generated docstring)
"""
文件 = TypeVar('文件', bound=Hashable)
"""Type variable for a hashable value, such as a `dict` key, bound to `Hashable`.

(AI generated docstring)
"""
文义 = TypeVar('文义')
"""Unbounded type variable for a value of any type.

(AI generated docstring)
"""

@runtime_checkable
class CallableFunction[**P, R](Protocol):
	"""Annotate a function that must have a name, in place of `Callable`.

	(AI generated docstring)

	You can write `CallableFunction` wherever you would write `collections.abc.Callable`, if the
	value must have a name. `CallableFunction[[int], str]` describes the same signature as
	`Callable[[int], str]`, and it also requires `__name__` and `__qualname__`.

	The Gap Between Reality and Type Checking
	-----------------------------------------
	Not every `Callable` has `__name__`. An instance of a class with a `__call__` method is a
	`Callable`, but the instance usually has no `__name__`. Type checkers handle this gap in
	different ways.

	- A type checker can pretend that every `Callable` has `__name__`. That is a lie, and your
		code could raise an `AttributeError` that you did not expect.
	- A type checker can report that it cannot guarantee `__name__`. You must guarantee
		`__name__` yourself, which defeats the purpose of a type checker.

	`CallableFunction` tries to bridge the gap. It makes the type checker more useful, and it does
	not suppress or hide a diagnostic. Your code can read `__name__`, because the annotation
	requires `__name__`. The type checker can report code that supplies a value without `__name__`.

	`CallableFunction` depends on what the type checker knows about the value. If the type checker
	incorrectly believes that the value has `__name__`, the type checker can accept the value.
	`CallableFunction` does not check the value at runtime.

	See Also
	--------
	`hunterMakesPy.coping.raiseIfNone`
		Make the type checker more useful when a value might be `None`.

	Functions With Names
	--------------------
	Each of the following values has `__name__` and `__qualname__`.

	- A function defined with Python keyword `def`, and a `lambda` function.
	- A built-in function, such as `len`, `operator.add`, `operator.pos`, and `operator.neg`.
	- A bound method, such as `instance.method`.
	- A function decorated with `functools.cache` or `functools.lru_cache`.
	- A function decorated by a decorator that uses `functools.wraps`.

	The following values do not have `__name__`, so they are not valid for `CallableFunction`.

	- An instance of a class with a `__call__` method and without `__name__`.
	- A `functools.partial` object without an added `__name__`.

	Signature Checking
	------------------
	`CallableFunction` checks a signature the same way that `Callable` checks a signature. A type
	checker reports an argument of the wrong type, reports a function with the wrong signature,
	and infers the actual return type of a call, not `Any`. `CallableFunction[..., R]` accepts
	any parameters.

	You can assign a `CallableFunction` to a variable annotated with `Callable`.

	Selected Attributes
	-------------------
	`CallableFunction` declares `__name__`, `__qualname__`, and `__call__`, and nothing else. The
	typeshed stubs for `functools.lru_cache` and `functools.wraps` declare the same two names,
	with the comment "as with ``Callable``, we'll assume that these attributes exist" [1]. Every
	`CallableFunction` also has `__module__` and `__doc__`, because every Python `object` has them.

	`CallableFunction` deliberately omits the other attributes of `types.FunctionType`, such as
	`__code__`, `__defaults__`, `__globals__`, `__closure__`, `__kwdefaults__`, and `__get__`.
	`CallableFunction` also omits `__wrapped__`. Built-in functions and cached functions do not
	have most of those attributes, and only a decorated function has `__wrapped__`. If
	`CallableFunction` declared those attributes, a type checker would reject `operator.add` and
	each function decorated with `functools.cache`. If you need `__code__` or another attribute of
	`types.FunctionType`, narrow the value with `isinstance(value, types.FunctionType)`.

	Read-Only Names
	---------------
	`CallableFunction` declares `__name__` and `__qualname__` as read-only properties, not as
	ordinary annotated attributes. A protocol attribute declared as `__name__: str` requires a
	value whose `__name__` can be assigned. The `__name__` of a bound method and the `__name__` of
	a `types.BuiltinFunctionType` cannot be assigned, so neither value satisfies that protocol.
	A read-only property accepts both read-only names and assignable names.

	Python raises `TypeError` if a class body assigns a value other than a `str` to
	`__qualname__`. Therefore, the `__qualname__` property exists only inside the Python block
	`if TYPE_CHECKING:`. Type checkers read the property, and the runtime class never contains it.

	Differences From `Callable`
	---------------------------
	`CallableFunction` is a `typing.Protocol`, but type checkers have built-in rules for
	`Callable`. The typeshed stub declares only `Callable: _SpecialForm` [2]. Therefore, a type
	checker can treat the two types differently, as in the first two situations below. The third
	difference is at runtime.

	- A type checker might narrow an argument through a `Callable` that returns `TypeIs[...]`, but
		not through a `CallableFunction` that returns `TypeIs[...]`.
	- A type checker might treat the `ParamSpec` `P` as invariant when you assign one
		`CallableFunction` to another `CallableFunction`. It might reject
		`CallableFunction[[object], int]` where the annotation is `CallableFunction[[int], int]`,
		but accept the same assignment for `Callable`. Assigning a function directly to a
		`CallableFunction` is not affected.
	- At runtime, `typing.get_args(Callable[[int], str])` returns `([int], str)`, but
		`typing.get_args(CallableFunction[[int], str])` returns `((int,), str)`. The difference
		affects only packages that read annotations at runtime, such as `pydantic` and `typer`.

	Runtime Checking
	----------------
	`isinstance(value, CallableFunction)` is `True` if `value` has `__name__` and `__call__`.
	`isinstance(instance.method, CallableFunction)` is `False` for a bound method, however.
	`typing.runtime_checkable` finds attributes with `inspect.getattr_static` [3], and a bound
	method supplies `__name__` only through dynamic attribute lookup. Do not use
	`isinstance(value, CallableFunction)` to identify a bound method.

	Examples
	--------
	From `mapFolding.tests.test_semiotics`, a test reports the name of the function under test.

		```python
		from hunterMakesPy import CallableFunction

		def test_dimensionCoordinateFunctionsReturnExpected(
			function: CallableFunction[[int], int], totalDimensions: int, expected: int
		) -> None:
			assertEqualTo(function(totalDimensions), expected, function.__name__, totalDimensions)
		```

	A variable holds a built-in function from `operator`.

		```python
		from hunterMakesPy import CallableFunction
		from operator import add

		direction: CallableFunction[[int, int], int] = add
		```

	References
	----------
	[1] typeshed, `stdlib/functools.pyi`
		https://github.com/python/typeshed/blob/main/stdlib/functools.pyi
	[2] typeshed, `stdlib/typing.pyi`
		https://github.com/python/typeshed/blob/main/stdlib/typing.pyi
	[3] Python documentation, `typing.runtime_checkable`
		https://docs.python.org/3/library/typing.html#typing.runtime_checkable
	"""

	@property
	#ruff: ignore[bad-dunder-method-name] #=SIN= Unofficially an official especially special not-special dunder
	def __name__(self) -> str:
		"""Name of the function."""
		...

	if TYPE_CHECKING:
		@property
		# ruff: ignore[bad-dunder-method-name] #=SIN= I think Shirley is joking.
		def __qualname__(self) -> str:
			"""Qualified name of the function."""
			...

	def __call__(self, *args: P.args, **kwargs: P.kwargs) -> R:
		"""Call the function."""
		...

class Parameters_writePython(TypedDict, total=False, closed=True):
	"""Choose what `hunterMakesPy.kitFilesystem.writePython` does with Python source.

	(AI generated docstring)

	Each value replaces the whole default. An absent key keeps the default.
	"""

	keepImportsUnused: bool
	"""Whether to keep every import, for a module that imports an object only so that something else can find the object."""
	settings_docstring: DocstringSettings
	settings_isort: dict[str, bool | int | str | list[str]]
	"""Keyword arguments of `isort.code`. The default is `settings_isortDEFAULT`."""
	settings_ruff: tuple[str, ...]
	"""Command-line arguments of `ruff format`. The default is `settings_ruffDEFAULT`."""
	settings_ruffCheck: tuple[str, ...]
	"""Command-line arguments of `ruff check --fix-only`. The default is `settings_ruffCheckDEFAULT`."""
