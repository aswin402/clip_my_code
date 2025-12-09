#!/usr/bin/env python3

from setuptools import setup, find_packages

with open('requirements.txt') as f:
    requirements = f.read().splitlines()

setup(
    name='code-extract-screenshot',
    version='1.0.0',
    description='Extract code from screenshots using OCR with GNOME style UI',
    author='Code Extract Contributors',
    url='https://github.com/yourusername/code-extract-screenshot',
    license='GPL-3.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=requirements,
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'code-extract-screenshot=main:main',
        ],
    },
    data_files=[
        ('share/applications', ['data/org.gnome.CodeExtract.desktop']),
        ('share/dbus-1/services', ['data/org.gnome.CodeExtract.service']),
        ('share/icons/hicolor/128x128/apps', ['assets/icons/app-icon.svg']),
    ],
    classifiers=[
        'Development Status :: 4 - Beta',
        'Environment :: X11 :: GTK',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: GNU General Public License v3 (GPLv3)',
        'Operating System :: POSIX :: Linux',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Utilities',
    ],
)
