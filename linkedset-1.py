from linkedbag import LinkedBag

class LinkedSet(LinkedBag):
    """A link-based set implementation."""

    def __init__(self, sourceCollection=None):
        """Sets the initial state of self, which includes the
        contents of sourceCollection, if it's present."""
        LinkedBag.__init__(self, sourceCollection)

    def add(self, item):
        """Adds item to self if it's not already present."""
        if item not in self:
            LinkedBag.add(self, item)

# Redundant methods like remove, clear, etc., are inherited from LinkedBag
