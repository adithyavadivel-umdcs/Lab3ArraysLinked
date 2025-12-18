from arraybag import ArrayBag

class ArraySet(ArrayBag):
    """An array-based set implementation."""

    def __init__(self, sourceCollection=None):
        """Sets the initial state of self, which includes the
        contents of sourceCollection, if it's present."""
        ArrayBag.__init__(self, sourceCollection)

    def add(self, item):
        """Adds item to self if it's not already present."""
        if item not in self:
            ArrayBag.add(self, item)

# Redundant methods like remove, clear, etc., are inherited from ArrayBag
