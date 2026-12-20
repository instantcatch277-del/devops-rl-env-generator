# DevOps RL Environment Generator

A small Python tool that builds self contained environments for testing AI models on common software engineering problems.

Each environment comes with a realistic broken setup and a known good fix so you can check whether the model actually solved it.

## What it does

Right now it can generate a few basic scenarios:

- A Docker project that fails to build because of a missing dependency
- A git repo with a broken CI step
- A Python script that crashes on a specific input

The idea is to make it easy to spin up these cases quickly without setting everything up by hand every time.

## How to use it

Clone the repo and install the requirements:

```bash
pip install -r requirements.txt
python generate_env.py --type docker
