class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, string):
        return sum(ord(char) for char in string)

    def add(self, key, value):
        hashed_key = self.hash(key)
        if hashed_key not in self.collection:
            self.collection[hashed_key] = {}
        self.collection[hashed_key][key] = value

    def remove(self, key):
        hashed_key = self.hash(key)
        if hashed_key in self.collection and key in self.collection[hashed_key]:
            del self.collection[hashed_key][key]
            if not self.collection[hashed_key]:
                del self.collection[hashed_key]

    def lookup(self, key):
        hashed_key = self.hash(key)
        if hashed_key in self.collection and key in self.collection[hashed_key]:
            return self.collection[hashed_key][key]
        return None

if __name__ == "__main__":
    table = HashTable()

    table.add("golf", 1)
    table.add("fog", 2)   # "golf" আর "fog" এর hash আলাদা, কিন্তু নিচের দুটো collision করে
    table.add("ab", 10)
    table.add("ba", 20)   # "ab" আর "ba" এর hash একই (195)

    print(table.collection)
    print(table.lookup("ab"))      # 10
    print(table.lookup("ba"))      # 20
    print(table.lookup("hello"))   # None

    table.remove("ab")
    print(table.lookup("ab"))      # None
    print(table.lookup("ba"))      # 20 (এটা আগের মতোই আছে)
    print(table.collection)