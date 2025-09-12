from __future__ import division, print_function, absolute_import, unicode_literals

import sys
import io
from optparse import OptionParser
from color_ssh.setting.color import *
from color_ssh.util.util import *

__all__ = []


class Setting(object):
    VERSION = 'color-cat %s' % __import__('color_ssh').__version__
    USAGE = '%prog [options...] [file ...]'

    def __init__(self, prefix=None, paths=None):
        """TODO: Implement this function"""
        self.prefix = prefix if prefix is not None else b''
        self.paths = paths if paths is not None else []

    def parse_args(self, argv, stdout=io2bytes(sys.stdout)):
        """
        :param argv: list of str
        :param stdout: binary-data stdout output
        """
        """TODO: Implement this function"""
        parser = OptionParser(usage=self.USAGE, version=self.VERSION)
        parser.add_option('-l', '--label', dest='label', 
                         help='label for prefix')
        parser.add_option('-c', '--color', dest='color',
                         help='color for prefix')
        parser.add_option('-s', '--separator', dest='separator', default=': ',
                         help='separator after label')
        
        options, args = parser.parse_args(argv[1:])
        
        # Set paths - use None for stdin if no files specified
        self.paths = args if args else [None]
        
        # Create prefix if label is provided
        if options.label:
            color = self._get_color(options.color) if options.color else None
            self.prefix = self._make_prefix(options.label, color, options.separator)
        else:
            self.prefix = b''
            
        return self

    @staticmethod
    def _get_color(label):
        """TODO: Implement this function"""
        # Map color names to color constants from the color module
        color_map = {
            'black': BLACK,
            'red': RED,
            'green': GREEN,
            'yellow': YELLOW,
            'blue': BLUE,
            'magenta': MAGENTA,
            'cyan': CYAN,
            'white': WHITE,
        }
        return color_map.get(label.lower(), b'')

    @staticmethod
    def _make_prefix(label, color, separator):
        """TODO: Implement this function"""
        if color:
            prefix = color + label.encode('utf-8') + separator.encode('utf-8')
        else:
            prefix = label.encode('utf-8') + separator.encode('utf-8')
        return prefix


def main(argv=sys.argv, stdin=io2bytes(sys.stdin), stdout=io2bytes(sys.stdout), stderr=io2bytes(sys.stderr)):
    """
    Main function
    """
    setting = Setting().parse_args(argv, stdout)

    # Note: Do not use 'fileinput' module because it causes a buffering problem.
    try:
        for path in setting.paths:
            fh = stdin if path is None else io.open(path, 'rb', 0)
            try:
                for line in iter(fh.readline, b''):
                    stdout.write(setting.prefix + line + RESET)
                    stdout.flush()
            finally:
                if fh is not stdin:
                    fh.close()

    except Exception as e:
        stderr.write(('%s: %s\n' % (e.__class__.__name__, e)).encode('utf-8', 'ignore'))
        return 1

    return 0
