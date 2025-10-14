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
        self.prefix = prefix
        self.paths = paths or []
        self.color = True
        self.separator = ': '

    def parse_args(self, argv, stdout=io2bytes(sys.stdout)):
        """
        :param argv: list of str
        :param stdout: binary-data stdout output
        """
        """TODO: Implement this function"""
        from optparse import OptionParser
        
        parser = OptionParser(usage=self.USAGE, version=self.VERSION)
        parser.add_option('--no-color', dest='color', action='store_false', 
                         default=True, help='disable color output')
        parser.add_option('-s', '--separator', dest='separator', 
                         default=': ', help='separator between prefix and content')
        
        options, args = parser.parse_args(argv[1:])
        
        self.color = options.color
        self.separator = options.separator
        self.paths = args if args else ['-']  # stdin if no files specified
        
        return options, args

    @staticmethod
    def _get_color(label):
        """TODO: Implement this function"""
        # ANSI color codes for different labels
        colors = {
            'red': '\033[31m',
            'green': '\033[32m', 
            'yellow': '\033[33m',
            'blue': '\033[34m',
            'magenta': '\033[35m',
            'cyan': '\033[36m',
            'white': '\033[37m',
            'reset': '\033[0m'
        }
        return colors.get(label, colors.get('reset', ''))

    @staticmethod
    def _make_prefix(label, color, separator):
        """TODO: Implement this function"""
        if not label:
            return ''
        
        reset = Setting._get_color('reset')
        if color and color != 'reset':
            color_code = Setting._get_color(color)
            return '%s%s%s%s' % (color_code, label, reset, separator)
        else:
            return '%s%s' % (label, separator)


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
