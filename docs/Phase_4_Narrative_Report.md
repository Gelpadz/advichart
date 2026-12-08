# Narrative Report 4: Documentation and Collaboration

**Project:** AdviChart — OOP Final Project  
**Group:** DS2C-G8  
**Leader:** Angelo T. Paderan  
**Members:** Raphy B. Anay, Kearby D. Obedencio, Athena Andrea Omandam, Dolly B. Rances  
**Verification date:** December 9, 2026 (Philippine time)

## Documentation and improvements

In Phase 4, our group focused on making AdviChart easier for other people to understand, install and use. We updated the README to explain the purpose of our library, its features, installation steps, sample code, OOP concepts and contributors. We also worked on setup.py and pyproject.toml, which contain the information needed to build the package. The repository includes an MIT license, a .gitignore file and a UML class diagram.

The new_main branch was checked at [commit 37d711c](https://github.com/Gelpadz/advichart/commit/37d711c2936ba65ac0134673f70148b8df399940). The package version is 0.1.0, and setup.py reads that version from __init__.py. The build configuration no longer duplicates project metadata. The README uses the new_main branch for its installation instructions and lists the 51 tests. The dependencies are declared in setup.py, although a separate requirements.txt file is not present.

## Collaboration and challenges

Our biggest challenge was not only writing code but working together on GitHub. We were not yet familiar with the proper use of branches, and some changes were committed directly to main without first being tested on a separate branch. When members made changes at different times, we sometimes had difficulty identifying which files were the latest. Our communication and coordination needed improvement because one person's update could affect another person's work.

The repository history shows four merged pull requests: #1 for the UML diagram, #2 for tests and the demo, #3 for pyproject.toml, and #4 for setup.py. These were merged into the earlier main branch, not new_main. This shows that we used pull requests at some points, even though we were not consistent in following that workflow. The new_main branch now contains the core package and consolidated tests. The contributor list identifies all five members, but individual collaborator permissions and meeting details were not independently verified.

We learned that main should be treated as the stable copy, not as a place to try unfinished changes. Our plan is to assign clear tasks, use individual branches, inform the group of updates, review pull requests together and run the tests before merging. We also need to avoid uploading incomplete files and use clear commit messages.

## Release preparation and verification

A local copy of the exact source, tests and packaging files (verified against Git blob hashes) was checked. The 51 tests passed and the demo produced three charts. Running the build command completed successfully:

```text
$ python setup.py sdist bdist_wheel
advichart-0.1.0.tar.gz
advichart-0.1.0-py3-none-any.whl
```

The wheel was installed into a separate local target using existing dependencies, and importing AdviChart and generating recommendations worked. Twine was not installed in the test environment, so Twine validation and a fully clean dependency installation remain pending. The build also emitted setuptools deprecation warnings, but it completed successfully.

Before Phase 5, we still need to improve validation of unusual datasets, decide whether to add separate helper functions, check collaborator access, run Twine, verify TestPyPI installation and publish to PyPI. This phase taught us that clear documentation and organized teamwork matter just as much as working code.

**Evidence:** [README](https://github.com/Gelpadz/advichart/blob/37d711c2936ba65ac0134673f70148b8df399940/README.md) · [Setup](https://github.com/Gelpadz/advichart/blob/37d711c2936ba65ac0134673f70148b8df399940/setup.py) · [Pull requests](https://github.com/Gelpadz/advichart/pulls?q=is%3Apr) · [Commit history](https://github.com/Gelpadz/advichart/commits/new_main).
