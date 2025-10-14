from __future__ import division, print_function, absolute_import, unicode_literals

import sys
import os

__all__ = ['PY3', 'arg2bytes', 'io2bytes']

PY3 = sys.version_info >= (3,)


def arg2bytes(arg):
    """TODO: Implement this function"""
    if arg is None:
        return None
    if PY3:
        if isinstance(arg, str):
            return arg.encode('utf-8')
        elif isinstance(arg, bytes):
            return arg
        else:
            return str(arg).encode('utf-8')
    else:
        if isinstance(arg, unicode):
            return arg.encode('utf-8')
        elif isinstance(arg, str):
            return arg
        else:
            return str(arg)


def io2bytes(fd):
    return fd.buffer if hasattr(fd, 'buffer') else fd
