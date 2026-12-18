from __future__ import annotations

import sys

def _run() -> None:
	print(sys.argv)


if __name__ == "__main__":
    _run()

r"""
(.venv) C:\apps\hunterMakesPy>py qq kgh kh
c:\apps\hunterMakesPy\.venv\Scripts\python.exe: can't open file 'C:\\apps\\hunterMakesPy\\qq': [Errno 2] No such file or directory

(.venv) C:\apps\hunterMakesPy>py -m qq kgh kh
['C:\\apps\\hunterMakesPy\\qq.py', 'kgh', 'kh']

(.venv) C:\apps\hunterMakesPy>py
Python 3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> import qq
>>> qq ukhn uhum
  File "<python-input-1>", line 1
    qq ukhn uhum
       ^^^^
SyntaxError: invalid syntax
>>> qq
<module 'qq' from 'C:\\apps\\hunterMakesPy\\qq.py'>
>>> qq()['jkgjhg']
Traceback (most recent call last):
  File "<python-input-3>", line 1, in <module>
    qq()['jkgjhg']
    ~~^^
TypeError: 'module' object is not callable
>>> qq.__name__
'qq'
>>> qq.__name__='main'
>>> qq.__name__
'main'
>>> qq.__dir__
<built-in function __dir__>
>>> qq.__dir__()
['__name__', '__doc__', '__package__', '__loader__', '__spec__', '__file__', '__builtins__', 'annotations', 'sys', '_run']
>>> qq.__loader__
<_frozen_importlib_external.SourceFileLoader object at 0x000002A7DC8B4B90>
>>> qq()['jkgjhg']
Traceback (most recent call last):
  File "<python-input-10>", line 1, in <module>
    qq()['jkgjhg']
    ~~^^
TypeError: 'module' object is not callable
>>> qq['jkgjhg']
Traceback (most recent call last):
  File "<python-input-11>", line 1, in <module>
    qq['jkgjhg']
    ~~^^^^^^^^^^
TypeError: 'module' object is not subscriptable
>>> qq(['jkgjhg'])
Traceback (most recent call last):
  File "<python-input-12>", line 1, in <module>
    qq(['jkgjhg'])
    ~~^^^^^^^^^^^^
TypeError: 'module' object is not callable
>>>
"""
