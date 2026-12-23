"""Classes whose instances exhibit one unusual behavior, named by that behavior."""
from __future__ import annotations

from collections import UserList
from typing import override, TYPE_CHECKING
import operator

if TYPE_CHECKING:
	from collections.abc import Iterator

class ListGrowsWhenIterated(UserList[int]):
	"""Append 89 each time iteration begins, so the length changes during iteration.

	An instance in a shared parameter grows with every consumer; every length still changes during iteration.
	"""

	@override
	def __iter__(self) -> Iterator[int]:
		self.append(89)
		return super().__iter__()

class SizedNotIterable:
	"""Have a length but no way to iterate, so `iter(instance)` raises `TypeError`.

	(AI generated docstring)
	"""

	def __len__(self) -> int:
		return 3

class StrReturnsNone:
	"""Return `None` from `__str__`, so `str(instance)` raises `TypeError`."""

	@override
	def __str__(self) -> str:
		return None  # ruff: ignore[invalid-str-return-type] # pyrefly: ignore[bad-return] # ty: ignore[invalid-explicit-return]

class StrReturnsNoneText:
	"""Return the text 'None' from `__str__`, which is text, not the object `None`."""

	@override
	def __str__(self) -> str:
		return 'None'

class StrDividesByZero:
	"""Divide by zero in `__str__`, so `str(instance)` raises `ZeroDivisionError`."""

	@override
	def __str__(self) -> str:
		return str(13 // 0)  # pyrefly: ignore[division-by-zero]

class StrFormatsBadSpecification:
	"""Format the instance with the specification 'NE' in `__str__`, so `str(instance)` raises `TypeError`."""

	@override
	def __str__(self) -> str:
		return format(self, 'NE')

class StrReadsAbsentAttribute:
	"""Read the absent attribute `north` in `__str__`, so `str(instance)` raises `AttributeError`."""

	@override
	def __str__(self) -> str:
		return operator.attrgetter('north')(self)
