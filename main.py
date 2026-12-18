"""Entry for make.fun bounty u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.
Copies the shipped 1024x1024 picture to /output/entry.png."""
import os, shutil, sys

def main():
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.isfile(src):
        sys.exit("entry.png missing next to main.py")
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")

if __name__ == "__main__":
    main()
