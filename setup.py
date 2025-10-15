from setuptools import setup, find_packages

setup(
    name='multilang-boilerplate',
    version='2.0.0',
    packages=find_packages(),
    install_requires=[
        'click>=8.0.0',
        'jinja2>=3.1.0',
        'pyyaml>=6.0',
        'cookiecutter>=2.1.0',
    ],
    entry_points={
        'console_scripts': [
            'mlboil = multilang_boilerplate.cli:main',
        ],
    },
    author='John Kravin',
    description='Generate production-ready multi-language monorepo boilerplates',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/johnkravin9-design/multilang-boilerplate',
    license='MIT',
    python_requires='>=3.8',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Topic :: Software Development :: Build Tools',
    ],
)
