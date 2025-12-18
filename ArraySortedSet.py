
from arraysortedbag import ArraySortedBag
from abstractset import AbstractSet

class ArraySortedSet(ArraySortedBag, AbstractSet):


    # Constructor
    def __init__(self, sourceCollection = None):

        ArraySortedBag.__init__(self, sourceCollection)
    def add(self, item):

        if not item in self:
            ArraySortedBag.add(self, item)

