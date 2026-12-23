"""Expected values and exceptions come from the docstrings of `hunterMakesPy.tests.conftestAnnex` unless a test's docstring names another basis."""
from __future__ import annotations

from hunterMakesPy.tests import (
	assert_allclose, assert_approx, assert_array_equal, assertEqualTo, messageTestFailure, messageTestFailure_ndarray)
from hunterMakesPy.tests.dataSamples.arrays import array2x3Primes, arrayRange, arrayRepeat, lookupArraysInteger
from typing import Any, TYPE_CHECKING
import numpy
import pytest
import re as regex

if TYPE_CHECKING:
	from numpy.typing import NDArray

markParametrizeFailures: pytest.MarkDecorator = pytest.mark.parametrize('actual, expected, function, arguments, keywordArguments, messageExpected', (
	pytest.param([13], [21], 'intInnit', (['NW'],), {}, "intInnit(['NW']) = [13], but expected = [21].", id='intInnit-positional'),
	pytest.param(
		13, 21, 'defineConcurrencyLimit', (), {'limit': 0.5, 'cpuTotal': 13}
		, 'defineConcurrencyLimit(limit=0.5, cpuTotal=13) = 13, but expected = 21.', id='defineConcurrencyLimit-keyword'
	),
	pytest.param('NE', 'SW', 'oopsieKwargsie', (), {}, "oopsieKwargsie() = 'NE', but expected = 'SW'.", id='oopsieKwargsie-none'),
))
"""Accepted recording: the message format, which reads as the call that produced `actual`."""

@markParametrizeFailures
def test_messageTestFailure(actual: Any, expected: Any, function: str, arguments: tuple[Any, ...], keywordArguments: dict[str, Any], messageExpected: str) -> None:
	assertEqualTo(
		messageTestFailure(actual, expected, function, *arguments, **keywordArguments)
		, messageExpected, messageTestFailure.__name__, actual, expected, function, *arguments, **keywordArguments
	)

@pytest.mark.parametrize('actual, expected', (
	pytest.param(13, 13, id='prime13'),
	pytest.param('NE', 'NE', id='stringNE'),
	pytest.param([13, 21], [13, 21], id='listFibonacci'),
	pytest.param(1, True, id='oneTrue'),
))
def test_assertEqualTo(actual: object, expected: object) -> None:
	"""`oneTrue` passes because the comparison is `==`, and `1 == True`."""
	assertEqualTo(actual, expected, assertEqualTo.__name__)

@markParametrizeFailures
def test_assertEqualToError(actual: Any, expected: Any, function: str, arguments: tuple[Any, ...], keywordArguments: dict[str, Any], messageExpected: str) -> None:
	with pytest.raises(AssertionError, match=f'^{regex.escape(messageExpected)}'):
		assertEqualTo(actual, expected, function, *arguments, **keywordArguments)

@pytest.mark.parametrize('actual, expected, pytest_rel, pytest_abs', (
	pytest.param(numpy.nan, numpy.nan, 1e-7, 0, id='NaN'),
	pytest.param(1.0, 1.0 + 1e-9, 1e-7, 0, id='withinRelativeTolerance'),
	pytest.param(0.0, 1e-13, 0, 1e-12, id='withinAbsoluteTolerance'),
	pytest.param([1.0, numpy.nan], [1.0 + 1e-9, numpy.nan], 1e-7, 0, id='listWithinRelativeTolerance'),
))
def test_assert_approx(actual: object, expected: object, pytest_rel: float, pytest_abs: float) -> None:
	assert_approx(actual, expected, pytest_rel, pytest_abs, assert_approx.__name__)

@pytest.mark.parametrize('actual, expected, pytest_rel, pytest_abs, messageExpected', (
	pytest.param(1.0, 1.001, 1e-7, 0, 'assert_approx() = 1.0, but expected = 1.001.', id='beyondRelativeTolerance'),
	pytest.param(0.0, 1e-9, 0, 1e-12, 'assert_approx() = 0.0, but expected = 1e-09.', id='beyondAbsoluteTolerance'),
	pytest.param(numpy.nan, 1.0, 1e-7, 0, 'assert_approx() = nan, but expected = 1.0.', id='NaNNumber'),
))
def test_assert_approxError(actual: object, expected: object, pytest_rel: float, pytest_abs: float, messageExpected: str) -> None:
	"""The message format is the accepted recording of `markParametrizeFailures`."""
	with pytest.raises(AssertionError, match=f'^{regex.escape(messageExpected)}'):
		assert_approx(actual, expected, pytest_rel, pytest_abs, assert_approx.__name__)

def test_assert_approxErrorArguments() -> None:
	with pytest.raises(AssertionError, match=f"^{regex.escape("oopsieKwargsie('NE', limit=0.5) = 13.0, but expected = 21.0.")}"):
		assert_approx(13.0, 21.0, 1e-7, 0, 'oopsieKwargsie', 'NE', limit=0.5)

@pytest.mark.parametrize('actual, expected, arguments, keywordArguments, messageExpected', (
	pytest.param(
		array2x3Primes, arrayRepeat, ('NE', 13), {'assumeAddSpaces': True}
		, "autoDecodingRLE('NE', 13, assumeAddSpaces=True) = actual.shape=(2, 3), actual.dtype=dtype('int64'), but expected.shape=(3,), expected.dtype=dtype('int64')."
		, id='array2x3Primes-arrayRepeat'
	),
	pytest.param(
		arrayRange, arrayRange.astype(numpy.float64), (), {}
		, "autoDecodingRLE() = actual.shape=(10,), actual.dtype=dtype('int64'), but expected.shape=(10,), expected.dtype=dtype('float64')."
		, id='arrayRange-float64'
	),
))
def test_messageTestFailure_ndarray(actual: NDArray[Any], expected: NDArray[Any], arguments: tuple[Any, ...], keywordArguments: dict[str, Any], messageExpected: str) -> None:
	"""Accepted recording: the message format, which reports shapes and dtypes and never the arrays."""
	assertEqualTo(
		messageTestFailure_ndarray(actual, expected, 'autoDecodingRLE', *arguments, **keywordArguments)
		, messageExpected, messageTestFailure_ndarray.__name__, actual.shape, expected.shape, *arguments, **keywordArguments
	)

def test_assert_array_equalErrorArguments() -> None:
	"""The failure names the call, and does not print the arrays that the call received as `actual` and `expected`.

	(AI generated docstring)
	"""
	with pytest.raises(AssertionError, match=regex.escape("autoDecodingRLE('NE', assumeAddSpaces=True) = actual.shape=(10,)")):
		assert_array_equal(arrayRange, arrayRange + 1, 'autoDecodingRLE', 'NE', assumeAddSpaces=True)

def test_assert_allcloseErrorArguments() -> None:
	with pytest.raises(AssertionError, match=regex.escape("autoDecodingRLE('NE', assumeAddSpaces=True) = actual.shape=(10,)")):
		assert_allclose(arrayRange, arrayRange + 1, 1e-7, 0, 'autoDecodingRLE', 'NE', assumeAddSpaces=True)

@pytest.mark.parametrize('arrayTarget', lookupArraysInteger.values(), ids=lookupArraysInteger.keys())
def test_assert_array_equal(arrayTarget: NDArray[numpy.integer[Any]]) -> None:
	assert_array_equal(arrayTarget, arrayTarget.copy(), assert_array_equal.__name__)

@pytest.mark.parametrize('actual, expected, match', (
	pytest.param(array2x3Primes, array2x3Primes.astype(numpy.float64), 'dtypes .* mismatch', id='array2x3Primes-float64'),
	pytest.param(arrayRepeat, numpy.array(191), 'shapes .* mismatch', id='arrayRepeat-scalar191'),
	pytest.param(arrayRange, arrayRange + 1, 'Mismatched elements', id='arrayRange-arrayRangePlus1'),
))
def test_assert_array_equalError(actual: NDArray[Any], expected: NDArray[Any], match: str) -> None:
	"""`numpy.testing` without `strict=True` accepts `array2x3Primes-float64` and `arrayRepeat-scalar191`."""
	with pytest.raises(AssertionError, match=match):
		assert_array_equal(actual, expected, assert_array_equal.__name__)

@pytest.mark.parametrize('actual, expected, rtol, atol', (
	pytest.param(numpy.array([numpy.nan, 1.0]), numpy.array([numpy.nan, 1.0]), 1e-7, 0, id='NaN'),
	pytest.param(numpy.array([1.0]), numpy.array([1.0 + 1e-9]), 1e-7, 0, id='withinRelativeTolerance'),
	pytest.param(numpy.array([0.0]), numpy.array([1e-13]), 0, 1e-12, id='withinAbsoluteTolerance'),
))
def test_assert_allclose(actual: NDArray[Any], expected: NDArray[Any], rtol: float, atol: float) -> None:
	assert_allclose(actual, expected, rtol, atol, assert_allclose.__name__)

@pytest.mark.parametrize('actual, expected, rtol, atol, match', (
	pytest.param(numpy.arange(3.0, dtype=numpy.float32), numpy.arange(3.0), 1e-7, 0, 'dtypes .* mismatch', id='float32-float64'),
	pytest.param(numpy.full(3, 0.5), numpy.array(0.5), 1e-7, 0, 'shapes .* mismatch', id='full3Half-scalarHalf'),
	pytest.param(numpy.array([1.0]), numpy.array([1.001]), 1e-7, 0, 'Mismatched elements', id='beyondRelativeTolerance'),
	pytest.param(numpy.array([0.0]), numpy.array([1e-9]), 0, 1e-12, 'Mismatched elements', id='beyondAbsoluteTolerance'),
))
def test_assert_allcloseError(actual: NDArray[Any], expected: NDArray[Any], rtol: float, atol: float, match: str) -> None:
	"""`numpy.testing` without `strict=True` accepts `float32-float64` and `full3Half-scalarHalf`."""
	with pytest.raises(AssertionError, match=match):
		assert_allclose(actual, expected, rtol, atol, assert_allclose.__name__)
