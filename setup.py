"""
Setup configuration for Emotion Detection package
"""

from setuptools import setup, find_packages

setup(
    name='emotion_detection',
    version='1.0.0',
    description='Emotion Detection using IBM Watson NLP',
    author='IBM Developer Skills Network',
    author_email='support@ibm.com',
    license='Apache License 2.0',
    packages=find_packages(),
    install_requires=[
        'Flask>=2.0.0',
        'ibm-watson>=5.0.0',
        'ibm-cloud-sdk-core>=3.0.0',
        'python-dotenv>=0.19.0',
        'pylint>=2.15.0'
    ],
    python_requires='>=3.8',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: Apache Software License',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
)

