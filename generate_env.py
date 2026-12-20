import os
import argparse

def create_env(env_type):
    folder = f"{env_type}_env"
    os.makedirs(folder, exist_ok=True)
    print(f"Created {folder}")
    # later this would write the broken Dockerfile or CI files

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--type", default="docker", help="docker, git, or python")
    args = parser.parse_args()
    create_env(args.type)
