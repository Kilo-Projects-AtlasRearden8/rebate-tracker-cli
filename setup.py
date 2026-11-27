from setuptools import setup, find_packages

setup(
    name="rebate-tracker-cli",
    version="0.1.0",
    description="Python CLI for shoppers tracking mail-in rebates and cash-back offers",
    packages=find_packages(),
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "rebate-tracker=rebate_tracker.cli:cli",
        ],
    },
)