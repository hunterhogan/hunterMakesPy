"""Test the identifiers that the docstring of `hunterMakesPy` lists as re-exported.

(AI generated docstring)
"""
from __future__ import annotations

import hunterMakesPy
import importlib
import pytest

@pytest.mark.parametrize('logicalPathModule, identifier', (
	pytest.param((logicalPathCoping := 'hunterMakesPy.coping'), 'PackageSettings', id='coping-PackageSettings'),
	pytest.param(logicalPathCoping, 'raiseIfNone', id='coping-raiseIfNone'),
	pytest.param((logicalPathSemiotics := 'hunterMakesPy.semiotics'), 'ansiColor', id='semiotics-ansiColor'),
	pytest.param(logicalPathSemiotics, 'ansiColorReset', id='semiotics-ansiColorReset'),
	pytest.param(logicalPathSemiotics, 'decreasing', id='semiotics-decreasing'),
	pytest.param(logicalPathSemiotics, 'errorL33T', id='semiotics-errorL33T'),
	pytest.param(logicalPathSemiotics, 'inclusive', id='semiotics-inclusive'),
	pytest.param(logicalPathSemiotics, 'oneIndexed', id='semiotics-oneIndexed'),
	pytest.param(logicalPathSemiotics, 'zeroIndexed', id='semiotics-zeroIndexed'),
	pytest.param((logicalPathTheTypes := 'hunterMakesPy.theTypes'), 'CallableFunction', id='theTypes-CallableFunction'),
	pytest.param(logicalPathTheTypes, 'ConcurrencyLimit', id='theTypes-ConcurrencyLimit'),
	pytest.param(logicalPathTheTypes, 'identifierDotAttribute', id='theTypes-identifierDotAttribute'),
	pytest.param(logicalPathTheTypes, 'Ordinals', id='theTypes-Ordinals'),
	pytest.param(logicalPathTheTypes, 'Parameters_writePython', id='theTypes-Parameters_writePython'),
	pytest.param(logicalPathTheTypes, '小于', id='theTypes-小于'),
	pytest.param(logicalPathTheTypes, '文义', id='theTypes-文义'),
	pytest.param(logicalPathTheTypes, '文件', id='theTypes-文件'),
))
def test_hunterMakesPy(logicalPathModule: str, identifier: str) -> None:
	assert getattr(hunterMakesPy, identifier) is getattr(importlib.import_module(logicalPathModule), identifier), (
		f'hunterMakesPy.{identifier} is not {logicalPathModule}.{identifier}.')
