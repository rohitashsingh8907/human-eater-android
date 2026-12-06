from pythonforandroid.recipes.hostpython3 import HostPython3Recipe

class HostPython310Recipe(HostPython3Recipe):
    version = "3.10.11"
    url = "https://github.com/python/cpython/archive/refs/tags/v{version}.tar.gz"
    patches = []

recipe = HostPython310Recipe()
