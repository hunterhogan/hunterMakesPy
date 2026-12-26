"""Expected values come from the docstrings of `hunterMakesPy.theTypes` and `hunterMakesPy` unless a test's docstring names another basis."""
from __future__ import annotations

from collections.abc import Hashable
from hunterMakesPy import CallableFunction, ConcurrencyLimit, identifierDotAttribute, Ordinals, Parameters_writePython, 小于, 文义, 文件
from hunterMakesPy.tests import assertEqualTo
from hunterMakesPy.tests.dataSamples.callables import (
	callableItemGetter, callablePartial, functionBuiltin, functionCached, functionPurePython, methodBoundPython)
from typing import TypeVar
import pytest
import typing

@pytest.mark.parametrize('value, expected', (
	pytest.param(functionPurePython, True, id='functionPurePython'),
	pytest.param(functionBuiltin, True, id='functionBuiltin'),
	pytest.param(functionCached, True, id='functionCached'),
	pytest.param(methodBoundPython, False, id='methodBoundPython'),
	pytest.param(callablePartial, False, id='callablePartial'),
	pytest.param(callableItemGetter, False, id='callableItemGetter'),
))
def test_CallableFunction(value: object, expected: bool) -> None:
	assert isinstance(value, CallableFunction) is expected, f'isinstance({value!r}, CallableFunction) expected {expected}.'

@pytest.mark.parametrize('parameters, returnType, expected', (
	pytest.param([int], str, ((int,), str), id='intToStr'),
	pytest.param([int, float], bool, ((int, float), bool), id='intFloatToBool'),
))
def test_CallableFunctionArguments(parameters: list[type], returnType: type, expected: tuple[tuple[type, ...], type]) -> None:
	assertEqualTo(typing.get_args(CallableFunction[parameters, returnType]), expected, typing.get_args.__name__, parameters, returnType)  # pyrefly: ignore[not-a-type] # ty: ignore[invalid-type-form]

def test_identifierDotAttribute() -> None:
	assert identifierDotAttribute is str, f'{identifierDotAttribute = }, but expected `str`.'

def test_ConcurrencyLimit() -> None:
	"""Reference: the type of `limit` in the docstring of `defineConcurrencyLimit`, which `ConcurrencyLimit` annotates."""
	assertEqualTo(ConcurrencyLimit, bool | float | int | None, 'ConcurrencyLimit')

def test_Parameters_writePython() -> None:
	assertEqualTo(
		(Parameters_writePython.__required_keys__, Parameters_writePython.__optional_keys__)
		, (frozenset(), frozenset(('keepImportsUnused', 'settings_docstring', 'settings_isort', 'settings_ruff', 'settings_ruffCheck')))
		, Parameters_writePython.__name__
	)

@pytest.mark.parametrize('typeVariable, expected', (
	pytest.param(小于, Ordinals, id='小于'),
	pytest.param(文义, None, id='文义'),
	pytest.param(文件, Hashable, id='文件'),
))
def test_TypeVar(typeVariable: TypeVar, expected: object) -> None:
	assert typeVariable.__bound__ is expected, f'{typeVariable!r}.__bound__ = {typeVariable.__bound__!r}, but {expected = }.'
