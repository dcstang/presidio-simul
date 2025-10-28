from setuptools import setup, find_packages

setup(
    name="presidio-test-data-generator",
    version="0.1.0",
    description="Simulated patient data generator for testing Microsoft Presidio redaction",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "presidio-analyzer>=2.2.354",
        "presidio-anonymizer>=2.2.354",
        "faker>=19.6.2",
        "faker-biology>=0.6.1",
        "pandas>=2.1.1",
        "numpy>=1.24.3",
        "pyyaml>=6.0.1",
    ],
    extras_require={
        "test": ["pytest>=7.4.2", "pytest-cov>=4.1.0"],
    },
)