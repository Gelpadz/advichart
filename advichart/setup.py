from pathlib import Path

from setuptools import find_packages, setup

setup(
    name="advichart",  # check this name is free on PyPI/TestPyPI before uploading
    version="0.2.0",
    description="A chart advisor: profiles a pandas DataFrame, ranks chart types and plots the best one.",
    long_description=Path("README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Your Group Name",
    author_email="your-email@example.com",
    url="https://github.com/your-username/advichart",
    license="MIT",
    packages=find_packages(exclude=["tests*"]),
    python_requires=">=3.9",
    install_requires=["pandas>=1.5", "matplotlib>=3.5"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Topic :: Scientific/Engineering :: Visualization",
    ],
)
