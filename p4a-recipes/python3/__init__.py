from pythonforandroid.recipes.python3 import Python3Recipe

class Python310Recipe(Python3Recipe):
    version = "3.10.11"
    url = "https://www.python.org/ftp/python/{version}/Python-{version}.tgz"

recipe = Python310Recipe()
