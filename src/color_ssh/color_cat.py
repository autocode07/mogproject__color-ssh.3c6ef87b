from __future__ import division, print_function, absolute_import, unicode_literals

import sys
import io
from optparse import OptionParser
from color_ssh.setting.color import *
from color_ssh.util.util import *

__all__ = []


class Setting(object):
    VERSION = 'color-cat %s' % __import__('color_ssh').__version__
    USAGE = """%prog [options...] [file ...]"""

    def __init__(self, prefix=None, paths=None):
        self.prefix = prefix
        self.paths = paths

    def parse_args(self, argv, stdout=io2bytes(sys.stdout)):
        """
        :param argv: list of str
        :param stdout: binary-data stdout output
        """
        parser = OptionParser(version=self.VERSION, usage=self.USAGE)

        parser.add_option(
            '-l', '--label', dest='label', default=b'', type='string', metavar='LABEL',
            help='set label name to LABEL'
        )
        parser.add_option(
            '-c', '--color', dest='color', default=None, type='string', metavar='COLOR',
            help='set output color to COLOR (available colors: %s)' % ', '.join(sorted(COLOR_NAMES.keys()))
        )
        parser.add_option(
            '-s', '--separator', dest='separator', default=b'|', type='string', metavar='SEPARATOR',
            help='set separator string to SEPARATOR (default: "|")'
        )

        option, args = parser.parse_args(argv[1:])

        # encode each arg string to bytes if Python3
        color = COLOR_NAMES.get(option.color.lower()) if option.color else self._get_color(option.label)
        if color is None:
            stdout.write(arg2bytes(parser.format_help().encode('utf-8')))
            stdout.write(b'\nInvalid color name: ' + arg2bytes(option.color) + b'\n')
            parser.exit(2)

        self.prefix = self._make_prefix(option.label, color, option.separator)
        self.paths = [arg2bytes(arg) for arg in args] or [None]
        return self

    @staticmethod
    def _get_color(label):
        index = 0
        for c in arg2bytes(label):
            index = (index + (c if PY3 else ord(c))) % len(COLOR_SET)
        return COLOR_SET[index]

    @staticmethod
    def _make_prefix(label, color, separator):
        return (INVERSE + color + arg2bytes(label) + RESET + arg2bytes(separator) + RESET if label else b'') + color


def main(argv=sys.argv, stdin=io2bytes(sys.stdin), stdout=io2bytes(sys.
    stdout), stderr=io2bytes(sys.stderr)):
    """
    Main function
    """
    try:
        setting = Setting().parse_args(argv, stdout)
        
        for path in setting.paths:
            if path is None:
                # Read from stdin
                input_stream = stdin
            else:
                # Read from file
                try:
                    input_stream = open(path, 'rb')
                except IOError as e:
                    stderr.write(b'color-cat: ' + path + b': ' + arg2bytes(str(e)) + b'\n')
                    continue
            
            try:
                for line in input_stream:
                    # Remove trailing newline if present, we'll add it back
                    if line.endswith(b'\n'):
                        line = line[:-1]
                    
                    # Output the line with prefix
                    stdout.write(setting.prefix + line + RESET + b'\n')
                    
            finally:
                if path is not None:
                    input_stream.close()
                    
    except SystemExit:
        # Let optparse handle its own exits
        raise
    except Exception as e:
        stderr.write(b'color-cat: ' + arg2bytes(str(e)) + b'\n')
        return 1
    
    return 0
