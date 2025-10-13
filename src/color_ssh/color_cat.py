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
        self.prefix = prefix or b''
        self.paths = paths or []

    def parse_args(self, argv, stdout=io2bytes(sys.stdout)):
        """
        :param argv: list of str
        :param stdout: binary-data stdout output
        """
        """TODO: Implement this function"""
        parser = OptionParser(usage=self.USAGE, version=self.VERSION)
        parser.add_option('-c', '--color', '--label', dest='label', default=None,
                         help='Color/label for prefix')
        parser.add_option('-s', '--separator', dest='separator', default=': ',
                         help='Separator between label and content')
        
        options, args = parser.parse_args(argv[1:])
        
        # If no files specified, use stdin (None)
        paths = args if args else [None]
        
        # Create prefix if label is provided
        if options.label:
            color = self._get_color(options.label)
            prefix = self._make_prefix(options.label, color, options.separator)
        else:
            prefix = b''
            
        return Setting(prefix=prefix, paths=paths)

    @staticmethod
    def _get_color(label):
        """TODO: Implement this function"""
        # Map common color names to color constants
        color_map = {
            'red': RED,
            'green': GREEN,
            'yellow': YELLOW,
            'blue': BLUE,
            'magenta': MAGENTA,
            'cyan': CYAN,
            'white': WHITE,
            'black': BLACK,
        }
        return color_map.get(label.lower(), WHITE)

    @staticmethod
    def _make_prefix(label, color, separator):
        """TODO: Implement this function"""
        if isinstance(label, str):
            label = label.encode('utf-8')
        if isinstance(separator, str):
            separator = separator.encode('utf-8')
        if isinstance(color, str):
            color = color.encode('utf-8')
            
        return color + label + RESET + separator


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
