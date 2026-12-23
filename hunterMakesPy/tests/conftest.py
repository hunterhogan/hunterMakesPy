"""Fixtures that own temporary files, the working directory, the import path, and isolated copies of samples that a target mutates."""
from __future__ import annotations

from hunterMakesPy.tests.dataSamples.classes import ListGrowsWhenIterated
from typing import TYPE_CHECKING
import pytest

if TYPE_CHECKING:
	from collections.abc import Collection
	from pathlib import Path
	from typing import Any

@pytest.fixture
def distributionInstalled(request: pytest.FixtureRequest, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
	"""Name, `cobraPy-stubs`, of a distribution that only one test has installed, and whose `METADATA` contains `request.param`.

	(AI generated docstring)
	"""
	pathSitePackages: Path = tmp_path / 'site-packages'
	pathMetadata: Path = pathSitePackages / 'cobrapy_stubs-2.3.5.dist-info'
	pathMetadata.mkdir(parents=True)
	(pathMetadata / 'METADATA').write_text(request.param, encoding='utf-8')
	monkeypatch.syspath_prepend(pathSitePackages)
	return 'cobraPy-stubs'

@pytest.fixture
def listInt_Allegedly(request: pytest.FixtureRequest) -> Collection[Any] | int | None:
	"""`request.param`, or, for a `ListGrowsWhenIterated`, a copy that only one test grows."""
	if isinstance(request.param, ListGrowsWhenIterated):
		return request.param.copy()
	return request.param

@pytest.fixture
def pathFilename(request: pytest.FixtureRequest, tmp_path: Path) -> Path:
	"""Path, in a directory owned by one test, of a Python file containing `request.param`, or of no file if `request.param` is `None`."""
	pathFilename: Path = tmp_path / 'moduleSample.py'
	if request.param is not None:
		pathFilename.write_text(request.param, encoding='utf-8')
	return pathFilename

@pytest.fixture
def pathPackageNamespace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
	"""Directory, owned by one test, of a namespace package: Python can import it, and it has no `__init__.py`.

	(AI generated docstring)
	"""
	pathPackageNamespace: Path = tmp_path / 'site-packages' / 'cobraNamespace'
	pathPackageNamespace.mkdir(parents=True)
	monkeypatch.syspath_prepend(pathPackageNamespace.parent)
	return pathPackageNamespace

@pytest.fixture
def pathWorkingDirectory(request: pytest.FixtureRequest, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
	"""Working directory, owned by one test, whose `pyproject.toml` contains `request.param`, or which has no `pyproject.toml` if `request.param` is `None`."""
	if request.param is not None:
		(tmp_path / 'pyproject.toml').write_text(request.param, encoding='utf-8')
	monkeypatch.chdir(tmp_path)
	return tmp_path
