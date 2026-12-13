settings_isortDEFAULT: dict[str, bool | int | str | list[str]] = {
	'add_imports': ['from __future__ import annotations'],
	'append_only': True,
	'atomic': True,
	'combine_as_imports': True,
	'extend_skip_glob': ['*.pyi'],
	'filter_files': True,
	'force_alphabetical_sort_within_sections': True,
	'from_first': True,
	'honor_noqa': True,
	'indent': '\t',
	'line_length': 140,
	'lines_after_imports': 1,
	'lines_between_types': 0,
	'multi_line_output': 4,
	'no_sections': True,
	'skip_gitignore': True,
	'use_parentheses': True,
}

settings_ruffDEFAULT: tuple[str, ...] = (
	'--config=line-length = 140',
	'--config=format = {indent-style = "tab",line-ending = "lf",nested-string-quote-style = "preferred",quote-style = "single",skip-magic-trailing-comma = true}',
)
