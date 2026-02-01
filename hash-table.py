class HashTable:
    def __init__(self):
        # Collection stores hashed keys pointing to nested dictionaries
        self.collection = {}

    def hash(self, key: str) -> int:
        """Compute the hash of the key as the sum of Unicode values of its characters."""
        return sum(ord(char) for char in key)

    def add(self, key: str, value):
        """Add a key-value pair to the hash table."""
        hashed_key = self.hash(key)
        if hashed_key not in self.collection:
            self.collection[hashed_key] = {}
        # Store the key-value pair in the nested dictionary
        self.collection[hashed_key][key] = value

    def remove(self, key: str):
        """Remove a key-value pair from the hash table if it exists."""
        hashed_key = self.hash(key)
        if hashed_key in self.collection:
            if key in self.collection[hashed_key]:
                del self.collection[hashed_key][key]
            # If the nested dict becomes empty, remove the hashed key
            if not self.collection[hashed_key]:
                del self.collection[hashed_key]

    def lookup(self, key: str):
        """Return the value associated with a key, or None if not found."""
        hashed_key = self.hash(key)
        if hashed_key in self.collection:
            return self.collection[hashed_key].get(key)
        return None


# Example Usage
if __name__ == "__main__":
    ht = HashTable()
    
    # Hash values
    print(ht.hash("golf"))  # 424
    print(ht.hash("dear"))  # 412
    print(ht.hash("read"))  # 412

    # Add key-value pairs
    ht.add("golf", "sport")
    ht.add("dear", "friend")
    ht.add("read", "book")
    ht.add("rose", "flower")
    print(ht.collection)  
    # {424: {'golf': 'sport'}, 412: {'dear': 'friend', 'read': 'book'}, 441: {'rose': 'flower'}}

    # Lookup
    print(ht.lookup("golf"))  # sport
    print(ht.lookup("cfc"))   # None

    # Remove
    ht.remove("golf")
    print(ht.lookup("golf"))  # None
    print(ht.collection)
