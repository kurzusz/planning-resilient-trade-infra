from setuptools import setup, find_packages

setup(
    name='planning_resilient_trade_infra',
    version='0.1.0',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    install_requires=[
        'pandas', 'numpy', 'scikit-learn', 'matplotlib', 'seaborn', 'openpyxl'
    ],
    entry_points={
        'console_scripts': [
            'trade-forecast=trade_forecast.cli:main',
        ],
    },
)
