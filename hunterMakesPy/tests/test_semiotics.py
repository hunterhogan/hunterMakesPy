"""Expected values and exceptions come from the docstrings of `hunterMakesPy.semiotics` unless a test's docstring names another basis."""
from __future__ import annotations

from hunterMakesPy import semiotics
from hunterMakesPy.semiotics import ansiColor, ansiColorReset, AnsiColors
from hunterMakesPy.tests import assertEqualTo
from hunterMakesPy.tests.dataSamples.terminal import escapeSequenceReset, lookupEscapeSequencesColor
from typing import Any, TYPE_CHECKING
import operator
import pytest

if TYPE_CHECKING:
	from collections.abc import Callable

@pytest.mark.parametrize('identifier, expected', (
	pytest.param('decreasing', -1, id='decreasing'),
	pytest.param('errorL33T', 31212012, id='errorL33T'),
	pytest.param('inclusive', 1, id='inclusive'),
	pytest.param('oneIndexed', 1, id='oneIndexed'),
	pytest.param('zeroIndexed', 1, id='zeroIndexed'),
))
def test_semanticConstants(identifier: str, expected: int) -> None:
	"""`oneIndexed` is a hand derivation: its docstring states no value, and the one-based index of an element exceeds its zero-based index by 1."""
	assertEqualTo(((constant := getattr(semiotics, identifier)), type(constant)), (expected, int), identifier)

def test_ansiColorReset() -> None:
	"""Reference: `escapeSequenceReset`."""
	assertEqualTo(ansiColorReset, escapeSequenceReset, 'ansiColorReset')

@pytest.mark.parametrize('identifier, expected', lookupEscapeSequencesColor.items(), ids=lookupEscapeSequencesColor.keys())
def test_AnsiColors(identifier: str, expected: str) -> None:
	"""Reference: `lookupEscapeSequencesColor`."""
	assertEqualTo(getattr(ansiColor, identifier), expected, AnsiColors.__name__, identifier)

def test_AnsiColorsIndexing() -> None:
	"""Reference: `lookupEscapeSequencesColor`, whose order is the order of the docstring's Attributes section; `typing.NamedTuple` indexes the fields in the order the class defines them."""
	assertEqualTo(tuple(ansiColor), tuple(lookupEscapeSequencesColor.values()), AnsiColors.__name__)

@pytest.mark.parametrize('operation, arguments, expected, match', (
	pytest.param(setattr, (ansiColor, 'GreenOnBlack', escapeSequenceReset), AttributeError, "can't set attribute", id='setattr'),
	pytest.param(operator.setitem, (ansiColor, 0, escapeSequenceReset), TypeError, 'does not support item assignment', id='setitem'),
))
def test_AnsiColorsError(operation: Callable[..., None], arguments: tuple[Any, ...], expected: type[Exception], match: str) -> None:
	"""The messages are accepted recordings from Python 3.12 through 3.15."""
	with pytest.raises(expected, match=match):
		operation(*arguments)
