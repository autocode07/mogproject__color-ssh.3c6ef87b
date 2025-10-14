import sys
from setuptools import setup, find_packages

try:
    # Work around a traceback on Python < 2.7.4 and < 3.3.1
    # http://bugs.python.org/issue15881#msg170215
    import multiprocessing  # unused
except ImportError:
    pass

SRC_DIR = 'src'


def get_version():
    """TODO: Implement this function"""
    import os
    import re
    
    # Try to read version from the package's __init__.py file
    init_file = os.path.join(SRC_DIR, 'color_ssh', '__init__.py')
    
    if os.path.exists(init_file):
        with open(init_file, 'r') as f:
            content = f.read()
            # Look for __version__ = 'x.y.z' or __version__ = "x.y.z"
            match = re.search(r"__version__\s*=\s*['\"]([^'\"]+)['\"]", content)
            if match:
                return match.group(1)
    
    # Fallback version if not found
    return '0.0.0'


setup(
    name='color-ssh',
    version=get_version(),
    description='Runs remote commands, colorfully.',
    author='mogproject',
    author_email='mogproj@gmail.com',
    license='Apache 2.0 License',
    url='https://github.com/mogproject/color-ssh',
    install_requires=[
    ],
    tests_require=[
        'six',
        'mog-commons >= 0.2.2',
    ],
    package_dir={'': SRC_DIR},
    packages=find_packages(SRC_DIR),
    include_package_data=True,
    test_suite='tests',
    entry_points="""
    [console_scripts]
    color-ssh = color_ssh.color_ssh:main
    color-cat = color_ssh.color_cat:main
    """,
)
