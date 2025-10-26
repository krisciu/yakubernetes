"""
Setup script for Yakubernetes
"""

from setuptools import setup, find_packages
import os

# Read the README for long description
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return "Yakub-themed wrapper for kubectl"

setup(
    name='yakubernetes',
    version='0.1.0',
    description='A Yakub-themed wrapper for kubectl',
    long_description=read_readme(),
    long_description_content_type='text/markdown',
    author='Yakubernetes Contributors',
    url='https://github.com/yourusername/yakubernetes',
    packages=find_packages(),
    install_requires=[
        'colorama>=0.4.6',
        'PyYAML>=6.0',
    ],
    scripts=['yakubectl'],
    python_requires='>=3.7',
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'Topic :: System :: Systems Administration',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    keywords='kubernetes kubectl wrapper yakub satire',
)

