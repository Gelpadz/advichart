    url="https://github.com/Gelpadz/advichart",

    project_urls={
        "Source Code": "https://github.com/Gelpadz/advichart",
        "Bug Reports": "https://github.com/Gelpadz/advichart/issues",
        "Documentation": "https://github.com/Gelpadz/advichart#readme",
    },

    license="MIT",
    license_files=["LICENSE"],

    packages=find_packages(
        include=("advichart", "advichart.*")
    ),

    python_requires=">=3.9",

    install_requires=[
        "pandas>=1.5",
        "matplotlib>=3.5",
    ],

    extras_require={
        "dev": [
            "pytest",
            "pytest-cov",
            "build",
            "wheel",
            "twine",
        ],
    },

    classifiers=[
        "Development Status :: 4 - Beta",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3 :: Only",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Visualization",
    ],

    keywords="chart visualization pandas matplotlib recommendation data science",

    zip_safe=False,
)

