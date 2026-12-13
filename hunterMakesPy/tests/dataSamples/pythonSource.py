"""Python source modules named by the state of their imports or their layout."""
from __future__ import annotations

sourceImportsUnsorted: str = (
	"import math\nimport collections\nfrom pathlib import PurePosixPath\n\n"
	"primes = collections.Counter([2, 3, 3, 5])\nnorth = PurePosixPath('north')\ntau = math.tau\n"
)
sourceImportsUnused: str = 'import sys\nimport os\nimport math\n\nfibonacci = 13\n'
sourceImportsUnusedThirdParty: str = 'import numpy\nimport math\n\nfibonacci = 21\n'
sourceImportsUsed: str = 'import math\n\nprimeGCD = math.gcd(221, 323)\n'
sourceLayoutLoose: str = (
	'north = """N\n\n\n\n# ==== E\n"""\n\n\n'
	'def south():\n    """S.\n\n\tExamples\n\t\t```python\n\t\teast(1\n\t\t\t, 2)\n\t\t```\n\t"""\n    return "S"   \n\n\n\nindices = [10]'
)
sourceParametersTight: str = 'def south(east: int=13, north: int =17, west: int= 19, up=23) -> int:\n\treturn east\n'
sourceParametersTightFormatSkip: str = (
	'def south(east: int=13, north: int =17, west: int= 19, up=23) -> int:  # fmt: skip\n\treturn east\n'
)
