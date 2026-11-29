"""ANSI escape sequences that set terminal colors, named by the colors they set.

(AI generated docstring)

Each sequence is `ESC[foreground;backgroundm`, with the Select Graphic Rendition codes of the ANSI standard: foreground 30 to 37
and background 40 to 47, in the order black, red, green, yellow, blue, magenta, cyan, and white. Code 0 resets every attribute.
Reference: https://en.wikipedia.org/wiki/ANSI_escape_code#Colors
"""
from __future__ import annotations

lookupEscapeSequencesColor: dict[str, str] = {
	'BlackOnCyan': '\x1b[30;46m',
	'BlackOnMagenta': '\x1b[30;45m',
	'BlackOnWhite': '\x1b[30;47m',
	'BlackOnYellow': '\x1b[30;43m',
	'BlueOnWhite': '\x1b[34;47m',
	'BlueOnYellow': '\x1b[34;43m',
	'CyanOnBlack': '\x1b[36;40m',
	'CyanOnBlue': '\x1b[36;44m',
	'CyanOnMagenta': '\x1b[36;45m',
	'GreenOnBlack': '\x1b[32;40m',
	'MagentaOnBlack': '\x1b[35;40m',
	'MagentaOnBlue': '\x1b[35;44m',
	'MagentaOnCyan': '\x1b[35;46m',
	'RedOnWhite': '\x1b[31;47m',
	'WhiteOnBlack': '\x1b[37;40m',
	'WhiteOnBlue': '\x1b[37;44m',
	'WhiteOnMagenta': '\x1b[37;45m',
	'WhiteOnRed': '\x1b[37;41m',
	'YellowOnBlack': '\x1b[33;40m',
	'YellowOnBlue': '\x1b[33;44m',
	'YellowOnRed': '\x1b[33;41m',
}
"""The sequence that sets each `ForegroundOnBackground` pair of colors, keyed by the pair, in the order of the `AnsiColors`
docstring's Attributes section.

(AI generated docstring)
"""

escapeSequenceReset: str = '\x1b[0m'
"""The sequence that resets every terminal attribute, Select Graphic Rendition code 0.

(AI generated docstring)
"""
