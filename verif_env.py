import sys
print("Python", sys.version.split()[0])
for nom in ["numpy", "pandas", "matplotlib"]:
    try:
        module = __import__(nom)
        print("OK  ", nom, module.__version__)
    except ImportError:
        print("MANQUE", nom)
