from setuptools import setup, find_packages

setup(
    name="clawweather",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A simple CLI tool to get current weather for any location",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/clawweather",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "clawweather=clawweather.__main__:main",
        ],
    },
)