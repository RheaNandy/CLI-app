from setuptools import setup

setup(
    name='sensor_analysis_tool',
    version='1.0',
    py_modules=['main'],
    install_requires=[
        'pandas',
        'numpy',
        'matplotlib',
        'openpyxl',
        'h5py'
    ],
    entry_points={
        'console_scripts': [
            'sensor-analysis=main:main',
        ],
    },
)
