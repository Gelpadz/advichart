"""Packaging script for AdviChart.

Build:   python setup.py sdist bdist_wheel
Install: pip install -e .
"""

import re
from pathlib import Path

from setuptools import find_packages, setup

HERE = Path(__file__).parent


def read_version() -> str:
    """Read __version__ from advichart/__init__.py (single source of truth).

    The file is parsed as text instead of imported, so building the package
    does not require pandas or matplotlib to be installed yet.
    """
    text = (HERE / "advichart" / "__init__.py").read_text(encoding="utf-8")
    match = re.search(r'^__version__\s*=\s*["\']([^"\']+)["\']', text, re.M)
    if not match:
        raise RuntimeError("Could not find __version__ in advichart/__init__.py")
    return match.group(1)


setup(
    name="advichart",
    version=read_version(),
    description="A Python library that advises the best chart for your data.",
    long_description=(HERE / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Raphy Anay, Kearby Obedencio, Athena Andrea Omandam, Angelo T. Paderan, Dolly Rances" ,
    author_email="angelo.paderan@1.ustp.edu.ph",  
    url="https://github.com/Gelpadz/advichart",
    license="MIT",
    packages=find_packages(exclude=("tests", "tests.*")),
    python_requires=">=3.9",
    install_requires=[
        "pandas>=1.5",
        "matplotlib>=3.5",
    ],
    extras_require={
        "dev": ["pytest", "pytest-cov"],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Education",
        "Topic :: Scientific/Engineering :: Visualization",
    ],
    keywords="chart visualization pandas matplotlib recommendation",
)
