# DevOps---Banking-System
Python based bank account system to demonstrate everything learnt in DevOps


## Branching Strategy

This project will use GitHub Flow as its branching strategy.
I chose GitHub Flow because it is simple and suitable for
a small project with one developer.

The main branch will contain stable and tested code.

The development process will be:

1. Create a new branch from main.
2. Make changes on the new branch.
3. Commit the changes with meaningful commit messages.
4. Create a pull request and link it to the relevant issue.
5. Review and test the changes.
6. Merge the changes into main.
7. Delete the completed branch.

### Branch Naming Conventions

- feature/ - New functionality
- fix/ - Bug fixes
- docs/ - Documentation
- test/ - Testing

## Unit Testing and Test Coverage

Unit tests were created using Python's unittest module.

Coverage.py was used to measure test coverage.

The initial coverage was 95%. An additional test was
added for invalid withdrawal inputs, increasing
statement coverage to 100%.

To run the unit tests:

    py -m unittest -v

To measure test coverage:

    py -m coverage run --source=bank_account -m unittest
    py -m coverage report -m

## Automatic Code Documentation

Python's built-in Pydoc module is used to automatically
generate documentation from the class and method docstrings.

To generate the HTML documentation:

    py -m pydoc -w bank_account

Open bank_account.html in a web browser to view it.

## Code Linting

Flake8 is used to check Python code for formatting
issues and coding standards.

The initial linting check identified 11 formatting
issues, which were corrected.

To install Flake8:

    py -m pip install flake8

To run linting:

    py -m flake8 bank_account.py test_bank_account.py

No output indicates that all linting checks have passed.