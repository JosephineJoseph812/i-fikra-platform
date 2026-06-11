from setuptools import setup, find_packages

setup(
    name="application",
    version="1.4.0",
    description=" Application Layer (CQRS, Result Pattern)",
    author="i-fikra",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
)