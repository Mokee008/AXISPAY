import sys, shutil
print("Python:", sys.version)
print("Git found:", bool(shutil.which("git")))
