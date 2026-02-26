from setuptools import setup, find_packages

setup(
    name="organiser-fichiers",
    version="1.0.0",
    description="Systeme d'organisation automatique des fichiers",
    packages=find_packages(),
    python_requires=">=3.7",
    entry_points={
        'console_scripts': [
            'organiser-fichiers=organiser_fichiers.cli:main',
        ],
    },
)
