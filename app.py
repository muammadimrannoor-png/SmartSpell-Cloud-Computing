# Code: import
# Meaning: Loads a module so its functions can be used.
# Code: os
# Meaning: A variable, function, class, module, or attribute name used by this code.
import os
# Code: import
# Meaning: Loads a module so its functions can be used.
# Code: urllib
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: request
# Meaning: Provides details about the incoming web request.
import urllib.request

# Code: DATASET_URL
# Meaning: The web address of the dictionary file.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
DATASET_URL = (
# Code: "https://raw.githubusercontent.com/"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    "https://raw.githubusercontent.com/"
# Code: "dwyl/english-words/master/words_alpha.txt"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    "dwyl/english-words/master/words_alpha.txt"
)
# Code: DATASET_PATH
# Meaning: The location where the dictionary file is stored.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: "/content/words_alpha.txt"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
DATASET_PATH = os.path.join(os.path.dirname(__file__), "words_alpha.txt")

# Reuse the dictionary file if it is already present in this Colab runtime.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: os
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: path
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: exists
# Meaning: Checks whether a file path exists.
# Code: DATASET_PATH
# Meaning: The location where the dictionary file is stored.
if not os.path.exists(DATASET_PATH):
# Code: print
# Meaning: Displays information in the output.
# Code: "Downloading English dictionary..."
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    print("Downloading English dictionary...")
# Code: urllib
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: request
# Meaning: Provides details about the incoming web request.
# Code: urlretrieve
# Meaning: Downloads a file from a URL.
# Code: DATASET_URL
# Meaning: The web address of the dictionary file.
# Code: DATASET_PATH
# Meaning: The location where the dictionary file is stored.
    urllib.request.urlretrieve(DATASET_URL, DATASET_PATH)

# Code: file_size
# Meaning: The downloaded file size.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: os
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: path
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: getsize
# Meaning: Returns a file's size in bytes.
# Code: DATASET_PATH
# Meaning: The location where the dictionary file is stored.
file_size = os.path.getsize(DATASET_PATH)
# Code: print
# Meaning: Displays information in the output.
# Code: "Dictionary downloaded/verified successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Dictionary downloaded/verified successfully!")
# Code: print
# Meaning: Displays information in the output.
# Code: "File location:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: DATASET_PATH
# Meaning: The location where the dictionary file is stored.
print("File location:", DATASET_PATH)
# Code: print
# Meaning: Displays information in the output.
# Code: "File size:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: round
# Meaning: Rounds a number to the requested precision.
# Code: file_size
# Meaning: The downloaded file size.
# Code: /
# Meaning: Divides one number by another.
# Code: 1024
# Meaning: A numeric value used by this calculation or setting.
# Code: *
# Meaning: Multiplies values or repeats a sequence.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
# Code: "MB"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("File size:", round(file_size / (1024 * 1024), 2), "MB")


# Code: with
# Meaning: Manages a resource such as an open file.
# Code: open
# Meaning: Opens a file.
# Code: DATASET_PATH
# Meaning: The location where the dictionary file is stored.
# Code: "r"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: encoding
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: "utf-8"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: as
# Meaning: Gives an imported module or value an alias.
# Code: file
# Meaning: The opened dictionary file.
with open(DATASET_PATH, "r", encoding="utf-8") as file:
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
    dictionary_words = [
# Code: line
# Meaning: One line read from the dictionary file.
# Code: strip
# Meaning: Removes spaces or line breaks from the beginning and end.
# Code: lower
# Meaning: Converts text to lowercase.
        line.strip().lower()
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: line
# Meaning: One line read from the dictionary file.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: file
# Meaning: The opened dictionary file.
        for line in file
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: line
# Meaning: One line read from the dictionary file.
# Code: strip
# Meaning: Removes spaces or line breaks from the beginning and end.
        if line.strip()
    ]

# Code: print
# Meaning: Displays information in the output.
# Code: "Dictionary loaded successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Dictionary loaded successfully!")
# Code: print
# Meaning: Displays information in the output.
# Code: "Total entries:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
print("Total entries:", len(dictionary_words))
# Code: print
# Meaning: Displays information in the output.
# Code: "\nFirst 20 entries:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("\nFirst 20 entries:")
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: word
# Meaning: The word currently being processed.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
# Code: 20
# Meaning: A numeric value used by this calculation or setting.
for word in dictionary_words[:20]:
# Code: print
# Meaning: Displays information in the output.
# Code: word
# Meaning: The word currently being processed.
    print(word)


# Keep alphabetic entries only and remove duplicates.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: sorted
# Meaning: Returns items in sorted order.
dictionary_words = sorted({
# Code: word
# Meaning: The word currently being processed.
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
    word for word in dictionary_words
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: word
# Meaning: The word currently being processed.
# Code: isalpha
# Meaning: Checks whether all characters are letters.
    if word.isalpha()
})

# Code: dictionary_word_set
# Meaning: A set used for fast membership checks.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: set
# Meaning: Creates a set of unique values.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
dictionary_word_set = set(dictionary_words)

# Code: print
# Meaning: Displays information in the output.
# Code: "DICTIONARY VERIFICATION"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("DICTIONARY VERIFICATION")
# Code: print
# Meaning: Displays information in the output.
# Code: "-----------------------"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("-----------------------")
# Code: print
# Meaning: Displays information in the output.
# Code: "Total dictionary words:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
print("Total dictionary words:", len(dictionary_words))
# Code: print
# Meaning: Displays information in the output.
# Code: "All entries alphabetic:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: all
# Meaning: Checks whether every item is true.
# Code: word
# Meaning: The word currently being processed.
# Code: isalpha
# Meaning: Checks whether all characters are letters.
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
print("All entries alphabetic:", all(word.isalpha() for word in dictionary_words))
# Code: print
# Meaning: Displays information in the output.
# Code: "All entries lowercase:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: all
# Meaning: Checks whether every item is true.
# Code: word
# Meaning: The word currently being processed.
# Code: ==
# Meaning: Checks whether two values are equal.
# Code: lower
# Meaning: Converts text to lowercase.
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
print("All entries lowercase:", all(word == word.lower() for word in dictionary_words))

# Code: test_words
# Meaning: Words used to test the program.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: "apple"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "computer"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "beautiful"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "programming"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
test_words = ["apple", "computer", "beautiful", "programming"]
# Code: print
# Meaning: Displays information in the output.
# Code: "\nChecking sample words:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("\nChecking sample words:")
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: word
# Meaning: The word currently being processed.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: test_words
# Meaning: Words used to test the program.
for word in test_words:
# Code: print
# Meaning: Displays information in the output.
# Code: word
# Meaning: The word currently being processed.
# Code: "->"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "Found"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: dictionary_word_set
# Meaning: A set used for fast membership checks.
# Code: else
# Meaning: Runs the alternative block.
# Code: "Not found"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    print(word, "->", "Found" if word in dictionary_word_set else "Not found")


# Code: class
# Meaning: Defines a new class.
# Code: HashTable
# Meaning: The class that stores and searches words using a hash table.
class HashTable:
# Code: def
# Meaning: Defines a function or method.
# Code: __init__
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: self
# Meaning: Refers to the current object.
# Code: capacity
# Meaning: The number of available Hash Table buckets.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 500009
# Meaning: A numeric value used by this calculation or setting.
    def __init__(self, capacity=500009):
# Code: self
# Meaning: Refers to the current object.
# Code: capacity
# Meaning: The number of available Hash Table buckets.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        self.capacity = capacity
# Code: self
# Meaning: Refers to the current object.
# Code: table
# Meaning: The list of Hash Table buckets.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: None
# Meaning: Represents the absence of a value.
# Code: *
# Meaning: Multiplies values or repeats a sequence.
# Code: capacity
# Meaning: The number of available Hash Table buckets.
        self.table = [None] * capacity
# Code: self
# Meaning: Refers to the current object.
# Code: size
# Meaning: The number of stored words.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
        self.size = 0
# Code: self
# Meaning: Refers to the current object.
# Code: collisions
# Meaning: The number of words sharing a bucket.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
        self.collisions = 0

# Code: def
# Meaning: Defines a function or method.
# Code: hash_function
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: self
# Meaning: Refers to the current object.
# Code: word
# Meaning: The word currently being processed.
    def hash_function(self, word):
# Code: hash_value
# Meaning: The numeric hash calculated for a word.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
        hash_value = 0
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: character
# Meaning: One character from a word.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: word
# Meaning: The word currently being processed.
# Code: lower
# Meaning: Converts text to lowercase.
        for character in word.lower():
# Code: hash_value
# Meaning: The numeric hash calculated for a word.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: *
# Meaning: Multiplies values or repeats a sequence.
# Code: 31
# Meaning: A numeric value used by this calculation or setting.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: ord
# Meaning: Returns a character's Unicode number.
# Code: character
# Meaning: One character from a word.
# Code: %
# Meaning: Returns the remainder after division.
# Code: self
# Meaning: Refers to the current object.
# Code: capacity
# Meaning: The number of available Hash Table buckets.
            hash_value = (hash_value * 31 + ord(character)) % self.capacity
# Code: return
# Meaning: Sends a result back to the caller.
# Code: hash_value
# Meaning: The numeric hash calculated for a word.
        return hash_value

# Code: def
# Meaning: Defines a function or method.
# Code: insert
# Meaning: Adds a word or item.
# Code: self
# Meaning: Refers to the current object.
# Code: word
# Meaning: The word currently being processed.
    def insert(self, word):
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
# Code: strip
# Meaning: Removes spaces or line breaks from the beginning and end.
        word = word.lower().strip()
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: word
# Meaning: The word currently being processed.
        if not word:
# Code: return
# Meaning: Sends a result back to the caller.
            return

# Code: index
# Meaning: The calculated position in a list or table.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: self
# Meaning: Refers to the current object.
# Code: hash_function
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word
# Meaning: The word currently being processed.
        index = self.hash_function(word)
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: self
# Meaning: Refers to the current object.
# Code: table
# Meaning: The list of Hash Table buckets.
# Code: index
# Meaning: The calculated position in a list or table.
# Code: is
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: None
# Meaning: Represents the absence of a value.
        if self.table[index] is None:
# Code: self
# Meaning: Refers to the current object.
# Code: table
# Meaning: The list of Hash Table buckets.
# Code: index
# Meaning: The calculated position in a list or table.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
            self.table[index] = []
# Code: elif
# Meaning: Checks another condition when the previous one was false.
# Code: word
# Meaning: The word currently being processed.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: self
# Meaning: Refers to the current object.
# Code: table
# Meaning: The list of Hash Table buckets.
# Code: index
# Meaning: The calculated position in a list or table.
        elif word in self.table[index]:
# Code: return
# Meaning: Sends a result back to the caller.
            return
# Code: else
# Meaning: Runs the alternative block.
        else:
# Code: self
# Meaning: Refers to the current object.
# Code: collisions
# Meaning: The number of words sharing a bucket.
# Code: +=
# Meaning: Adds to an existing variable and stores the result.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
            self.collisions += 1

# Code: self
# Meaning: Refers to the current object.
# Code: table
# Meaning: The list of Hash Table buckets.
# Code: index
# Meaning: The calculated position in a list or table.
# Code: append
# Meaning: Adds an item to a list.
# Code: word
# Meaning: The word currently being processed.
        self.table[index].append(word)
# Code: self
# Meaning: Refers to the current object.
# Code: size
# Meaning: The number of stored words.
# Code: +=
# Meaning: Adds to an existing variable and stores the result.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
        self.size += 1

# Code: def
# Meaning: Defines a function or method.
# Code: search
# Meaning: Checks whether a word exists.
# Code: self
# Meaning: Refers to the current object.
# Code: word
# Meaning: The word currently being processed.
    def search(self, word):
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
# Code: strip
# Meaning: Removes spaces or line breaks from the beginning and end.
        word = word.lower().strip()
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: word
# Meaning: The word currently being processed.
        if not word:
# Code: return
# Meaning: Sends a result back to the caller.
# Code: False
# Meaning: Boolean value meaning no or off.
            return False
# Code: index
# Meaning: The calculated position in a list or table.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: self
# Meaning: Refers to the current object.
# Code: hash_function
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word
# Meaning: The word currently being processed.
        index = self.hash_function(word)
# Code: bucket
# Meaning: A Hash Table slot that can contain words.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: self
# Meaning: Refers to the current object.
# Code: table
# Meaning: The list of Hash Table buckets.
# Code: index
# Meaning: The calculated position in a list or table.
        bucket = self.table[index]
# Code: return
# Meaning: Sends a result back to the caller.
# Code: bucket
# Meaning: A Hash Table slot that can contain words.
# Code: is
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: None
# Meaning: Represents the absence of a value.
# Code: and
# Meaning: Requires both conditions to be true.
# Code: word
# Meaning: The word currently being processed.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
        return bucket is not None and word in bucket

# Code: def
# Meaning: Defines a function or method.
# Code: display_info
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: self
# Meaning: Refers to the current object.
    def display_info(self):
# Code: print
# Meaning: Displays information in the output.
# Code: "HASH TABLE INFORMATION"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
        print("HASH TABLE INFORMATION")
# Code: print
# Meaning: Displays information in the output.
# Code: "----------------------"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
        print("----------------------")
# Code: print
# Meaning: Displays information in the output.
# Code: "Capacity:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: self
# Meaning: Refers to the current object.
# Code: capacity
# Meaning: The number of available Hash Table buckets.
        print("Capacity:", self.capacity)
# Code: print
# Meaning: Displays information in the output.
# Code: "Total stored words:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: self
# Meaning: Refers to the current object.
# Code: size
# Meaning: The number of stored words.
        print("Total stored words:", self.size)
# Code: print
# Meaning: Displays information in the output.
# Code: "Total collisions:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: self
# Meaning: Refers to the current object.
# Code: collisions
# Meaning: The number of words sharing a bucket.
        print("Total collisions:", self.collisions)
# Code: print
# Meaning: Displays information in the output.
# Code: "Load factor:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: round
# Meaning: Rounds a number to the requested precision.
# Code: self
# Meaning: Refers to the current object.
# Code: size
# Meaning: The number of stored words.
# Code: /
# Meaning: Divides one number by another.
# Code: capacity
# Meaning: The number of available Hash Table buckets.
# Code: 4
# Meaning: A numeric value used by this calculation or setting.
        print("Load factor:", round(self.size / self.capacity, 4))

# Code: print
# Meaning: Displays information in the output.
# Code: "Hash Table class created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Hash Table class created successfully!")


# Code: spell_hash_table
# Meaning: The Hash Table containing dictionary words.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: HashTable
# Meaning: The class that stores and searches words using a hash table.
spell_hash_table = HashTable()

# Code: print
# Meaning: Displays information in the output.
# Code: "Inserting dictionary words..."
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Inserting dictionary words...")
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: word
# Meaning: The word currently being processed.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
for word in dictionary_words:
# Code: spell_hash_table
# Meaning: The Hash Table containing dictionary words.
# Code: insert
# Meaning: Adds a word or item.
# Code: word
# Meaning: The word currently being processed.
    spell_hash_table.insert(word)

# Code: print
# Meaning: Displays information in the output.
# Code: "\nDictionary insertion completed!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("\nDictionary insertion completed!")
# Code: spell_hash_table
# Meaning: The Hash Table containing dictionary words.
# Code: display_info
# Meaning: A variable, function, class, module, or attribute name used by this code.
spell_hash_table.display_info()


# Code: class
# Meaning: Defines a new class.
# Code: TrieNode
# Meaning: The class for one node in the Trie.
class TrieNode:
# Code: def
# Meaning: Defines a function or method.
# Code: __init__
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: self
# Meaning: Refers to the current object.
    def __init__(self):
# Code: self
# Meaning: Refers to the current object.
# Code: children
# Meaning: The child nodes stored under a Trie node.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        self.children = {}
# Code: self
# Meaning: Refers to the current object.
# Code: is_end_of_word
# Meaning: A Boolean check that tests whether the condition is true.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: False
# Meaning: Boolean value meaning no or off.
        self.is_end_of_word = False

# Code: print
# Meaning: Displays information in the output.
# Code: "TrieNode class created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("TrieNode class created successfully!")


# Code: class
# Meaning: Defines a new class.
# Code: Trie
# Meaning: The class that stores words in a prefix tree.
class Trie:
# Code: def
# Meaning: Defines a function or method.
# Code: __init__
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: self
# Meaning: Refers to the current object.
    def __init__(self):
# Code: self
# Meaning: Refers to the current object.
# Code: root
# Meaning: The starting node of the Trie.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: TrieNode
# Meaning: The class for one node in the Trie.
        self.root = TrieNode()

# Code: def
# Meaning: Defines a function or method.
# Code: insert
# Meaning: Adds a word or item.
# Code: self
# Meaning: Refers to the current object.
# Code: word
# Meaning: The word currently being processed.
    def insert(self, word):
# Code: current_node
# Meaning: The current Trie node.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: self
# Meaning: Refers to the current object.
# Code: root
# Meaning: The starting node of the Trie.
        current_node = self.root
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
        word = word.lower()

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: character
# Meaning: One character from a word.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: word
# Meaning: The word currently being processed.
        for character in word:
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: character
# Meaning: One character from a word.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: current_node
# Meaning: The current Trie node.
# Code: children
# Meaning: The child nodes stored under a Trie node.
            if character not in current_node.children:
# Code: current_node
# Meaning: The current Trie node.
# Code: children
# Meaning: The child nodes stored under a Trie node.
# Code: character
# Meaning: One character from a word.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: TrieNode
# Meaning: The class for one node in the Trie.
                current_node.children[character] = TrieNode()
# Code: current_node
# Meaning: The current Trie node.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: children
# Meaning: The child nodes stored under a Trie node.
# Code: character
# Meaning: One character from a word.
            current_node = current_node.children[character]

# Code: current_node
# Meaning: The current Trie node.
# Code: is_end_of_word
# Meaning: A Boolean check that tests whether the condition is true.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: True
# Meaning: Boolean value meaning yes or on.
        current_node.is_end_of_word = True

# Code: def
# Meaning: Defines a function or method.
# Code: search
# Meaning: Checks whether a word exists.
# Code: self
# Meaning: Refers to the current object.
# Code: word
# Meaning: The word currently being processed.
    def search(self, word):
# Code: current_node
# Meaning: The current Trie node.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: self
# Meaning: Refers to the current object.
# Code: root
# Meaning: The starting node of the Trie.
        current_node = self.root
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
        word = word.lower()

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: character
# Meaning: One character from a word.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: word
# Meaning: The word currently being processed.
        for character in word:
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: character
# Meaning: One character from a word.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: current_node
# Meaning: The current Trie node.
# Code: children
# Meaning: The child nodes stored under a Trie node.
            if character not in current_node.children:
# Code: return
# Meaning: Sends a result back to the caller.
# Code: False
# Meaning: Boolean value meaning no or off.
                return False
# Code: current_node
# Meaning: The current Trie node.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: children
# Meaning: The child nodes stored under a Trie node.
# Code: character
# Meaning: One character from a word.
            current_node = current_node.children[character]

# Code: return
# Meaning: Sends a result back to the caller.
# Code: current_node
# Meaning: The current Trie node.
# Code: is_end_of_word
# Meaning: A Boolean check that tests whether the condition is true.
        return current_node.is_end_of_word

# Code: def
# Meaning: Defines a function or method.
# Code: collect_words
# Meaning: Collects words from Trie nodes.
# Code: self
# Meaning: Refers to the current object.
# Code: node
# Meaning: A Trie node in the tree.
# Code: current_prefix
# Meaning: The letters collected so far.
# Code: words
# Meaning: A collection of words.
    def collect_words(self, node, current_prefix, words):
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: node
# Meaning: A Trie node in the tree.
# Code: is_end_of_word
# Meaning: A Boolean check that tests whether the condition is true.
        if node.is_end_of_word:
# Code: words
# Meaning: A collection of words.
# Code: append
# Meaning: Adds an item to a list.
# Code: current_prefix
# Meaning: The letters collected so far.
            words.append(current_prefix)

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: character
# Meaning: One character from a word.
# Code: child_node
# Meaning: A child node in the Trie.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: node
# Meaning: A Trie node in the tree.
# Code: children
# Meaning: The child nodes stored under a Trie node.
# Code: items
# Meaning: Returns key-value pairs from a dictionary.
        for character, child_node in node.children.items():
# Code: self
# Meaning: Refers to the current object.
# Code: collect_words
# Meaning: Collects words from Trie nodes.
# Code: child_node
# Meaning: A child node in the Trie.
# Code: current_prefix
# Meaning: The letters collected so far.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: character
# Meaning: One character from a word.
# Code: words
# Meaning: A collection of words.
            self.collect_words(child_node, current_prefix + character, words)

# Code: def
# Meaning: Defines a function or method.
# Code: starts_with
# Meaning: Finds words that begin with a prefix.
# Code: self
# Meaning: Refers to the current object.
# Code: prefix
# Meaning: The beginning letters used for prefix search.
# Code: limit
# Meaning: The maximum number of returned items.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: None
# Meaning: Represents the absence of a value.
    def starts_with(self, prefix, limit=None):
# Code: current_node
# Meaning: The current Trie node.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: self
# Meaning: Refers to the current object.
# Code: root
# Meaning: The starting node of the Trie.
        current_node = self.root
# Code: prefix
# Meaning: The beginning letters used for prefix search.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
        prefix = prefix.lower()

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: character
# Meaning: One character from a word.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: prefix
# Meaning: The beginning letters used for prefix search.
        for character in prefix:
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: character
# Meaning: One character from a word.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: current_node
# Meaning: The current Trie node.
# Code: children
# Meaning: The child nodes stored under a Trie node.
            if character not in current_node.children:
# Code: return
# Meaning: Sends a result back to the caller.
                return []
# Code: current_node
# Meaning: The current Trie node.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: children
# Meaning: The child nodes stored under a Trie node.
# Code: character
# Meaning: One character from a word.
            current_node = current_node.children[character]

# Code: words
# Meaning: A collection of words.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        words = []
# Code: self
# Meaning: Refers to the current object.
# Code: collect_words
# Meaning: Collects words from Trie nodes.
# Code: current_node
# Meaning: The current Trie node.
# Code: prefix
# Meaning: The beginning letters used for prefix search.
# Code: words
# Meaning: A collection of words.
        self.collect_words(current_node, prefix, words)
# Code: return
# Meaning: Sends a result back to the caller.
# Code: words
# Meaning: A collection of words.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: limit
# Meaning: The maximum number of returned items.
# Code: is
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: None
# Meaning: Represents the absence of a value.
# Code: else
# Meaning: Runs the alternative block.
        return words if limit is None else words[:limit]

# Code: def
# Meaning: Defines a function or method.
# Code: candidates_within_distance
# Meaning: Finds candidate words within an edit-distance limit.
# Code: self
# Meaning: Refers to the current object.
# Code: word
# Meaning: The word currently being processed.
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
# Code: max_candidates
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: 5000
# Meaning: A numeric value used by this calculation or setting.
    def candidates_within_distance(self, word, max_distance=2, max_candidates=5000):
        # Trie-guided edit-distance search; unlike prefix-only search,
        # this can find corrections even when the first letter is wrong.
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
        word = word.lower()
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: word
# Meaning: The word currently being processed.
        if not word:
# Code: return
# Meaning: Sends a result back to the caller.
            return []

# Code: results
# Meaning: A list of results.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        results = []
# Code: initial_row
# Meaning: The initial edit-distance row.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: list
# Meaning: Creates a list.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: word
# Meaning: The word currently being processed.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
        initial_row = list(range(len(word) + 1))

# Code: def
# Meaning: Defines a function or method.
# Code: visit
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: node
# Meaning: A Trie node in the tree.
# Code: prefix
# Meaning: The beginning letters used for prefix search.
# Code: previous_row
# Meaning: The previous edit-distance row.
# Code: previous_previous_row
# Meaning: The row before the previous edit-distance row.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: None
# Meaning: Represents the absence of a value.
# Code: previous_char
# Meaning: A variable, function, class, module, or attribute name used by this code.
        def visit(node, prefix, previous_row, previous_previous_row=None, previous_char=None):
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: results
# Meaning: A list of results.
# Code: >=
# Meaning: Checks whether the left value is larger or equal.
# Code: max_candidates
# Meaning: A variable, function, class, module, or attribute name used by this code.
            if len(results) >= max_candidates:
# Code: return
# Meaning: Sends a result back to the caller.
                return

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: char
# Meaning: A character in a word.
# Code: child
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: node
# Meaning: A Trie node in the tree.
# Code: children
# Meaning: The child nodes stored under a Trie node.
# Code: items
# Meaning: Returns key-value pairs from a dictionary.
            for char, child in node.children.items():
# Code: current_row
# Meaning: The current edit-distance row.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: previous_row
# Meaning: The previous edit-distance row.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
                current_row = [previous_row[0] + 1]

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: column
# Meaning: The current column in the edit-distance table.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: word
# Meaning: The word currently being processed.
# Code: +
# Meaning: Adds values or joins sequences.
                for column in range(1, len(word) + 1):
# Code: insert_cost
# Meaning: The cost of inserting a character.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: current_row
# Meaning: The current edit-distance row.
# Code: column
# Meaning: The current column in the edit-distance table.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: +
# Meaning: Adds values or joins sequences.
                    insert_cost = current_row[column - 1] + 1
# Code: delete_cost
# Meaning: The cost of deleting a character.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: previous_row
# Meaning: The previous edit-distance row.
# Code: column
# Meaning: The current column in the edit-distance table.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
                    delete_cost = previous_row[column] + 1
# Code: replace_cost
# Meaning: The cost of replacing a character.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: previous_row
# Meaning: The previous edit-distance row.
# Code: column
# Meaning: The current column in the edit-distance table.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: word
# Meaning: The word currently being processed.
# Code: !=
# Meaning: Checks whether two values are different.
# Code: char
# Meaning: A character in a word.
                    replace_cost = previous_row[column - 1] + (word[column - 1] != char)
# Code: value
# Meaning: A value being calculated or returned.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: min
# Meaning: Returns the smallest value.
# Code: insert_cost
# Meaning: The cost of inserting a character.
# Code: delete_cost
# Meaning: The cost of deleting a character.
# Code: replace_cost
# Meaning: The cost of replacing a character.
                    value = min(insert_cost, delete_cost, replace_cost)

                    # Adjacent transposition: e.g. "teh" -> "the".
# Code: if
# Meaning: Runs a block only when a condition is true.
                    if (
# Code: previous_previous_row
# Meaning: The row before the previous edit-distance row.
# Code: is
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: None
# Meaning: Represents the absence of a value.
                        previous_previous_row is not None
# Code: and
# Meaning: Requires both conditions to be true.
# Code: column
# Meaning: The current column in the edit-distance table.
# Code: >
# Meaning: Checks whether the left value is larger.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
                        and column > 1
# Code: and
# Meaning: Requires both conditions to be true.
# Code: char
# Meaning: A character in a word.
# Code: ==
# Meaning: Checks whether two values are equal.
# Code: word
# Meaning: The word currently being processed.
# Code: column
# Meaning: The current column in the edit-distance table.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
                        and char == word[column - 2]
# Code: and
# Meaning: Requires both conditions to be true.
# Code: previous_char
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: ==
# Meaning: Checks whether two values are equal.
# Code: word
# Meaning: The word currently being processed.
# Code: column
# Meaning: The current column in the edit-distance table.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
                        and previous_char == word[column - 1]
                    ):
# Code: value
# Meaning: A value being calculated or returned.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: min
# Meaning: Returns the smallest value.
# Code: previous_previous_row
# Meaning: The row before the previous edit-distance row.
# Code: column
# Meaning: The current column in the edit-distance table.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
                        value = min(value, previous_previous_row[column - 2] + 1)

# Code: current_row
# Meaning: The current edit-distance row.
# Code: append
# Meaning: Adds an item to a list.
# Code: value
# Meaning: A value being calculated or returned.
                    current_row.append(value)

# Code: next_prefix
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: prefix
# Meaning: The beginning letters used for prefix search.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: char
# Meaning: A character in a word.
                next_prefix = prefix + char

# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: child
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: is_end_of_word
# Meaning: A Boolean check that tests whether the condition is true.
# Code: and
# Meaning: Requires both conditions to be true.
# Code: current_row
# Meaning: The current edit-distance row.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: <=
# Meaning: Checks whether the left value is smaller or equal.
# Code: max_distance
# Meaning: The largest allowed edit distance.
                if child.is_end_of_word and current_row[-1] <= max_distance:
# Code: results
# Meaning: A list of results.
# Code: append
# Meaning: Adds an item to a list.
# Code: next_prefix
# Meaning: A variable, function, class, module, or attribute name used by this code.
                    results.append(next_prefix)

# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: min
# Meaning: Returns the smallest value.
# Code: current_row
# Meaning: The current edit-distance row.
# Code: <=
# Meaning: Checks whether the left value is smaller or equal.
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: and
# Meaning: Requires both conditions to be true.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: results
# Meaning: A list of results.
# Code: <
# Meaning: Checks whether the left value is smaller.
# Code: max_candidates
# Meaning: A variable, function, class, module, or attribute name used by this code.
                if min(current_row) <= max_distance and len(results) < max_candidates:
# Code: visit
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: child
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: next_prefix
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: current_row
# Meaning: The current edit-distance row.
# Code: previous_row
# Meaning: The previous edit-distance row.
# Code: char
# Meaning: A character in a word.
                    visit(child, next_prefix, current_row, previous_row, char)

# Code: visit
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: self
# Meaning: Refers to the current object.
# Code: root
# Meaning: The starting node of the Trie.
# Code: ""
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: initial_row
# Meaning: The initial edit-distance row.
        visit(self.root, "", initial_row)
# Code: return
# Meaning: Sends a result back to the caller.
# Code: results
# Meaning: A list of results.
        return results

# Code: print
# Meaning: Displays information in the output.
# Code: "Trie class with word, prefix and typo-candidate search created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Trie class with word, prefix and typo-candidate search created successfully!")


# Code: spell_trie
# Meaning: The Trie containing dictionary words.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: Trie
# Meaning: The class that stores words in a prefix tree.
spell_trie = Trie()

# Code: print
# Meaning: Displays information in the output.
# Code: "Loading dictionary into Trie..."
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Loading dictionary into Trie...")
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: word
# Meaning: The word currently being processed.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
for word in dictionary_words:
# Code: spell_trie
# Meaning: The Trie containing dictionary words.
# Code: insert
# Meaning: Adds a word or item.
# Code: word
# Meaning: The word currently being processed.
    spell_trie.insert(word)

# Code: print
# Meaning: Displays information in the output.
# Code: "\nDictionary loaded into Trie successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("\nDictionary loaded into Trie successfully!")
# Code: print
# Meaning: Displays information in the output.
# Code: "Total dictionary words:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: dictionary_words
# Meaning: The loaded list of dictionary words.
print("Total dictionary words:", len(dictionary_words))

# Code: test_words
# Meaning: Words used to test the program.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: "apple"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "computer"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "programming"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "applle"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "computerr"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
test_words = ["apple", "computer", "programming", "applle", "computerr"]
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: word
# Meaning: The word currently being processed.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: test_words
# Meaning: Words used to test the program.
for word in test_words:
# Code: print
# Meaning: Displays information in the output.
# Code: word
# Meaning: The word currently being processed.
# Code: "->"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "Word found!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: spell_trie
# Meaning: The Trie containing dictionary words.
# Code: search
# Meaning: Checks whether a word exists.
# Code: else
# Meaning: Runs the alternative block.
# Code: "Word not found!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    print(word, "->", "Word found!" if spell_trie.search(word) else "Word not found!")

# Code: print
# Meaning: Displays information in the output.
# Code: "\nFirst 20 words beginning with 'comp':"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("\nFirst 20 words beginning with 'comp':")
# Code: print
# Meaning: Displays information in the output.
# Code: spell_trie
# Meaning: The Trie containing dictionary words.
# Code: starts_with
# Meaning: Finds words that begin with a prefix.
# Code: "comp"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: limit
# Meaning: The maximum number of returned items.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 20
# Meaning: A numeric value used by this calculation or setting.
print(spell_trie.starts_with("comp", limit=20))


# Code: def
# Meaning: Defines a function or method.
# Code: levenshtein_distance
# Meaning: Calculates the minimum insert, delete, and replace operations.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
def levenshtein_distance(word1, word2):
# Code: m
# Meaning: The length of the first word.
# Code: n
# Meaning: The length of the second word.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
    m, n = len(word1), len(word2)
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: *
# Meaning: Multiplies values or repeats a sequence.
# Code: n
# Meaning: The length of the second word.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: _
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: m
# Meaning: The length of the first word.
    dp = [[0] * (n + 1) for _ in range(m + 1)]

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: i
# Meaning: A loop counter or row index.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: m
# Meaning: The length of the first word.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
    for i in range(m + 1):
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        dp[i][0] = i
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: j
# Meaning: A loop counter or column index.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: n
# Meaning: The length of the second word.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
    for j in range(n + 1):
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: j
# Meaning: A loop counter or column index.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        dp[0][j] = j

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: i
# Meaning: A loop counter or row index.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: m
# Meaning: The length of the first word.
# Code: +
# Meaning: Adds values or joins sequences.
    for i in range(1, m + 1):
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: j
# Meaning: A loop counter or column index.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: n
# Meaning: The length of the second word.
# Code: +
# Meaning: Adds values or joins sequences.
        for j in range(1, n + 1):
# Code: cost
# Meaning: The edit cost for the current character comparison.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: i
# Meaning: A loop counter or row index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: ==
# Meaning: Checks whether two values are equal.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: j
# Meaning: A loop counter or column index.
# Code: else
# Meaning: Runs the alternative block.
            cost = 0 if word1[i - 1] == word2[j - 1] else 1
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: j
# Meaning: A loop counter or column index.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: min
# Meaning: Returns the smallest value.
            dp[i][j] = min(
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: j
# Meaning: A loop counter or column index.
# Code: +
# Meaning: Adds values or joins sequences.
                dp[i - 1][j] + 1,
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: j
# Meaning: A loop counter or column index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: +
# Meaning: Adds values or joins sequences.
                dp[i][j - 1] + 1,
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: j
# Meaning: A loop counter or column index.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: cost
# Meaning: The edit cost for the current character comparison.
                dp[i - 1][j - 1] + cost
            )
# Code: return
# Meaning: Sends a result back to the caller.
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: m
# Meaning: The length of the first word.
# Code: n
# Meaning: The length of the second word.
    return dp[m][n]


# Code: def
# Meaning: Defines a function or method.
# Code: damerau_levenshtein_distance
# Meaning: Calculates edit distance and also counts adjacent letter swaps.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
def damerau_levenshtein_distance(word1, word2):
    # Optimal String Alignment distance; counts adjacent letter swaps as one edit.
# Code: m
# Meaning: The length of the first word.
# Code: n
# Meaning: The length of the second word.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
    m, n = len(word1), len(word2)
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: *
# Meaning: Multiplies values or repeats a sequence.
# Code: n
# Meaning: The length of the second word.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: _
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: m
# Meaning: The length of the first word.
    dp = [[0] * (n + 1) for _ in range(m + 1)]

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: i
# Meaning: A loop counter or row index.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: m
# Meaning: The length of the first word.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
    for i in range(m + 1):
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        dp[i][0] = i
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: j
# Meaning: A loop counter or column index.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: n
# Meaning: The length of the second word.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
    for j in range(n + 1):
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: j
# Meaning: A loop counter or column index.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        dp[0][j] = j

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: i
# Meaning: A loop counter or row index.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: m
# Meaning: The length of the first word.
# Code: +
# Meaning: Adds values or joins sequences.
    for i in range(1, m + 1):
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: j
# Meaning: A loop counter or column index.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: range
# Meaning: Creates a sequence of numbers for looping.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: n
# Meaning: The length of the second word.
# Code: +
# Meaning: Adds values or joins sequences.
        for j in range(1, n + 1):
# Code: cost
# Meaning: The edit cost for the current character comparison.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: i
# Meaning: A loop counter or row index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: ==
# Meaning: Checks whether two values are equal.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: j
# Meaning: A loop counter or column index.
# Code: else
# Meaning: Runs the alternative block.
            cost = 0 if word1[i - 1] == word2[j - 1] else 1
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: j
# Meaning: A loop counter or column index.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: min
# Meaning: Returns the smallest value.
            dp[i][j] = min(
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: j
# Meaning: A loop counter or column index.
# Code: +
# Meaning: Adds values or joins sequences.
                dp[i - 1][j] + 1,
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: j
# Meaning: A loop counter or column index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: +
# Meaning: Adds values or joins sequences.
                dp[i][j - 1] + 1,
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: j
# Meaning: A loop counter or column index.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: cost
# Meaning: The edit cost for the current character comparison.
                dp[i - 1][j - 1] + cost
            )
# Code: if
# Meaning: Runs a block only when a condition is true.
            if (
# Code: i
# Meaning: A loop counter or row index.
# Code: >
# Meaning: Checks whether the left value is larger.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: and
# Meaning: Requires both conditions to be true.
# Code: j
# Meaning: A loop counter or column index.
                i > 1 and j > 1
# Code: and
# Meaning: Requires both conditions to be true.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: i
# Meaning: A loop counter or row index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: ==
# Meaning: Checks whether two values are equal.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: j
# Meaning: A loop counter or column index.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
                and word1[i - 1] == word2[j - 2]
# Code: and
# Meaning: Requires both conditions to be true.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: i
# Meaning: A loop counter or row index.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
# Code: ==
# Meaning: Checks whether two values are equal.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: j
# Meaning: A loop counter or column index.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
                and word1[i - 2] == word2[j - 1]
            ):
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: i
# Meaning: A loop counter or row index.
# Code: j
# Meaning: A loop counter or column index.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: min
# Meaning: Returns the smallest value.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
                dp[i][j] = min(dp[i][j], dp[i - 2][j - 2] + 1)

# Code: return
# Meaning: Sends a result back to the caller.
# Code: dp
# Meaning: A dynamic-programming table of edit-distance values.
# Code: m
# Meaning: The length of the first word.
# Code: n
# Meaning: The length of the second word.
    return dp[m][n]


# Code: print
# Meaning: Displays information in the output.
# Code: "Levenshtein and transposition-aware edit distance functions created!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Levenshtein and transposition-aware edit distance functions created!")
# Code: print
# Meaning: Displays information in the output.
# Code: "applle -> apple:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: damerau_levenshtein_distance
# Meaning: Calculates edit distance and also counts adjacent letter swaps.
# Code: "applle"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "apple"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("applle -> apple:", damerau_levenshtein_distance("applle", "apple"))
# Code: print
# Meaning: Displays information in the output.
# Code: "teh -> the:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: damerau_levenshtein_distance
# Meaning: Calculates edit distance and also counts adjacent letter swaps.
# Code: "teh"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "the"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("teh -> the:", damerau_levenshtein_distance("teh", "the"))
# Code: print
# Meaning: Displays information in the output.
# Code: "hlelo -> hello:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: damerau_levenshtein_distance
# Meaning: Calculates edit distance and also counts adjacent letter swaps.
# Code: "hlelo"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "hello"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("hlelo -> hello:", damerau_levenshtein_distance("hlelo", "hello"))


# Code: def
# Meaning: Defines a function or method.
# Code: check_spelling
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word
# Meaning: The word currently being processed.
def check_spelling(word):
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
# Code: strip
# Meaning: Removes spaces or line breaks from the beginning and end.
    word = word.lower().strip()
# Code: return
# Meaning: Sends a result back to the caller.
# Code: spell_hash_table
# Meaning: The Hash Table containing dictionary words.
# Code: search
# Meaning: Checks whether a word exists.
# Code: word
# Meaning: The word currently being processed.
    return spell_hash_table.search(word)

# Code: print
# Meaning: Displays information in the output.
# Code: "Spell checking function created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Spell checking function created successfully!")


# Frequency scores help prefer familiar English words over obscure dictionary entries.
# This optional package is installed in Step 6.7.1. Until then, ranking falls back
# to edit distance and prefix similarity.
# Code: def
# Meaning: Defines a function or method.
# Code: common_prefix_length
# Meaning: Counts matching characters from the start of two words.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
def common_prefix_length(word1, word2):
# Code: count
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
    count = 0
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: char1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: char2
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: zip
# Meaning: Pairs corresponding items from iterables.
# Code: word1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word2
# Meaning: A variable, function, class, module, or attribute name used by this code.
    for char1, char2 in zip(word1, word2):
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: char1
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: !=
# Meaning: Checks whether two values are different.
# Code: char2
# Meaning: A variable, function, class, module, or attribute name used by this code.
        if char1 != char2:
# Code: break
# Meaning: Stops the current loop.
            break
# Code: count
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: +=
# Meaning: Adds to an existing variable and stores the result.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
        count += 1
# Code: return
# Meaning: Sends a result back to the caller.
# Code: count
# Meaning: A variable, function, class, module, or attribute name used by this code.
    return count

# Code: print
# Meaning: Displays information in the output.
# Code: "Suggestion-ranking helper created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Suggestion-ranking helper created successfully!")


# Code: from
# Meaning: Selects a module to import from.
# Code: functools
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: import
# Meaning: Loads a module so its functions can be used.
# Code: lru_cache
# Meaning: A variable, function, class, module, or attribute name used by this code.
from functools import lru_cache

# Code: @
# Meaning: Applies a decorator to a function or class.
# Code: lru_cache
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: maxsize
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 20000
# Meaning: A numeric value used by this calculation or setting.
@lru_cache(maxsize=20000)
# Code: def
# Meaning: Defines a function or method.
# Code: generate_suggestions
# Meaning: Generates and ranks possible spelling corrections.
# Code: word
# Meaning: The word currently being processed.
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: None
# Meaning: Represents the absence of a value.
# Code: limit
# Meaning: The maximum number of returned items.
# Code: 5
# Meaning: A numeric value used by this calculation or setting.
def generate_suggestions(word, max_distance=None, limit=5):
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
# Code: strip
# Meaning: Removes spaces or line breaks from the beginning and end.
    word = word.lower().strip()

# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: word
# Meaning: The word currently being processed.
# Code: or
# Meaning: Requires at least one condition to be true.
# Code: isalpha
# Meaning: Checks whether all characters are letters.
    if not word or not word.isalpha():
# Code: return
# Meaning: Sends a result back to the caller.
        return []

    # Short words are highly ambiguous, so use a stricter threshold.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: is
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: None
# Meaning: Represents the absence of a value.
    if max_distance is None:
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: word
# Meaning: The word currently being processed.
# Code: <=
# Meaning: Checks whether the left value is smaller or equal.
# Code: 4
# Meaning: A numeric value used by this calculation or setting.
# Code: else
# Meaning: Runs the alternative block.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
        max_distance = 1 if len(word) <= 4 else 2

# Code: candidates
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: spell_trie
# Meaning: The Trie containing dictionary words.
# Code: candidates_within_distance
# Meaning: Finds candidate words within an edit-distance limit.
    candidates = spell_trie.candidates_within_distance(
# Code: word
# Meaning: The word currently being processed.
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        word, max_distance=max_distance
    )

# Code: ranked
# Meaning: Candidate words prepared for sorting.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
    ranked = []
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: candidate
# Meaning: A possible corrected word.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: candidates
# Meaning: A variable, function, class, module, or attribute name used by this code.
    for candidate in candidates:
# Code: distance
# Meaning: The number of edits needed to change one word into another.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: damerau_levenshtein_distance
# Meaning: Calculates edit distance and also counts adjacent letter swaps.
# Code: word
# Meaning: The word currently being processed.
# Code: candidate
# Meaning: A possible corrected word.
        distance = damerau_levenshtein_distance(word, candidate)
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: distance
# Meaning: The number of edits needed to change one word into another.
# Code: <=
# Meaning: Checks whether the left value is smaller or equal.
# Code: max_distance
# Meaning: The largest allowed edit distance.
        if distance <= max_distance:
# Code: ranked
# Meaning: Candidate words prepared for sorting.
# Code: append
# Meaning: Adds an item to a list.
            ranked.append((
# Code: candidate
# Meaning: A possible corrected word.
                candidate,
# Code: distance
# Meaning: The number of edits needed to change one word into another.
                distance,
# Code: common_prefix_length
# Meaning: Counts matching characters from the start of two words.
# Code: word
# Meaning: The word currently being processed.
# Code: candidate
# Meaning: A possible corrected word.
                common_prefix_length(word, candidate)
            ))

    # Initial ranking: closest edit distance, then shared prefix.
# Code: ranked
# Meaning: Candidate words prepared for sorting.
# Code: sort
# Meaning: Sorts a list in place.
# Code: key
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lambda
# Meaning: Creates a small anonymous function.
# Code: item
# Meaning: A variable, function, class, module, or attribute name used by this code.
    ranked.sort(key=lambda item: (
# Code: item
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
# Code: abs
# Meaning: Returns the absolute value.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: word
# Meaning: The word currently being processed.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
        item[1], -item[2], abs(len(word) - len(item[0])), item[0]
    ))
# Code: return
# Meaning: Sends a result back to the caller.
# Code: candidate
# Meaning: A possible corrected word.
# Code: distance
# Meaning: The number of edits needed to change one word into another.
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: _
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: ranked
# Meaning: Candidate words prepared for sorting.
# Code: limit
# Meaning: The maximum number of returned items.
    return [(candidate, distance) for candidate, distance, _ in ranked[:limit]]

# Code: print
# Meaning: Displays information in the output.
# Code: "Improved Trie candidate-search function created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Improved Trie candidate-search function created successfully!")


# Code: def
# Meaning: Defines a function or method.
# Code: spell_check_word
# Meaning: Checks one word and returns its spelling status.
# Code: word
# Meaning: The word currently being processed.
def spell_check_word(word):
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: strip
# Meaning: Removes spaces or line breaks from the beginning and end.
# Code: lower
# Meaning: Converts text to lowercase.
    word = word.strip().lower()

# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: word
# Meaning: The word currently being processed.
# Code: or
# Meaning: Requires at least one condition to be true.
# Code: isalpha
# Meaning: Checks whether all characters are letters.
    if not word or not word.isalpha():
# Code: return
# Meaning: Sends a result back to the caller.
        return {
# Code: "word"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: word
# Meaning: The word currently being processed.
            "word": word,
# Code: "status"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "Invalid input"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
            "status": "Invalid input",
# Code: "suggestions"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
            "suggestions": []
        }

# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: check_spelling
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: word
# Meaning: The word currently being processed.
    if check_spelling(word):
# Code: return
# Meaning: Sends a result back to the caller.
        return {
# Code: "word"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: word
# Meaning: The word currently being processed.
            "word": word,
# Code: "status"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "Correct spelling"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
            "status": "Correct spelling",
# Code: "suggestions"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
            "suggestions": []
        }

# Code: return
# Meaning: Sends a result back to the caller.
    return {
# Code: "word"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: word
# Meaning: The word currently being processed.
        "word": word,
# Code: "status"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "Possible spelling mistake"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
        "status": "Possible spelling mistake",
# Code: "suggestions"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: generate_suggestions
# Meaning: Generates and ranks possible spelling corrections.
# Code: word
# Meaning: The word currently being processed.
        "suggestions": generate_suggestions(word)
    }

# Code: print
# Meaning: Displays information in the output.
# Code: "Complete word spell checker function created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Complete word spell checker function created successfully!")


# Code: import
# Meaning: Loads a module so its functions can be used.
# Code: re
# Meaning: A variable, function, class, module, or attribute name used by this code.
import re

# Code: WORD_PATTERN
# Meaning: The regular expression used to find words in text.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: re
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: compile
# Meaning: Compiles a regular expression.
# Code: r"[A-Za-z]+(?:['’][A-Za-z]+)?"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
WORD_PATTERN = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?")

# Code: COMMON_CONTRACTIONS
# Meaning: A set of common shortened word forms.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
COMMON_CONTRACTIONS = {
# Code: "i'm"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "you're"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "we're"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "they're"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "it's"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "that's"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "there's"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    "i'm", "you're", "we're", "they're", "it's", "that's", "there's",
# Code: "what's"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "who's"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "can't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "won't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "don't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "doesn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "didn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    "what's", "who's", "can't", "won't", "don't", "doesn't", "didn't",
# Code: "isn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "aren't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "wasn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "weren't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "hasn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "haven't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "hadn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    "isn't", "aren't", "wasn't", "weren't", "hasn't", "haven't", "hadn't",
# Code: "couldn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "wouldn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "shouldn't"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "i've"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "we've"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "they've"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    "couldn't", "wouldn't", "shouldn't", "i've", "we've", "they've",
# Code: "you've"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "i'll"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "we'll"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "they'll"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "you'll"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "let's"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    "you've", "i'll", "we'll", "they'll", "you'll", "let's"
}

# Code: def
# Meaning: Defines a function or method.
# Code: spell_check_sentence
# Meaning: Checks words found in a sentence.
# Code: sentence
# Meaning: The input sentence.
def spell_check_sentence(sentence):
# Code: results
# Meaning: A list of results.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
    results = []

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: match
# Meaning: Finds text matching a regular expression.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: WORD_PATTERN
# Meaning: The regular expression used to find words in text.
# Code: finditer
# Meaning: Finds every regex match in text.
# Code: sentence
# Meaning: The input sentence.
    for match in WORD_PATTERN.finditer(sentence):
# Code: original_word
# Meaning: The word exactly as it appeared in the input.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: match
# Meaning: Finds text matching a regular expression.
# Code: group
# Meaning: Returns the matched text.
        original_word = match.group()
# Code: normalized
# Meaning: The normalized lowercase word.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: original_word
# Meaning: The word exactly as it appeared in the input.
# Code: lower
# Meaning: Converts text to lowercase.
        normalized = original_word.lower()

        # Leave contractions and possessive forms alone rather than splitting
        # them into misleading dictionary lookups.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: "'"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: normalized
# Meaning: The normalized lowercase word.
# Code: or
# Meaning: Requires at least one condition to be true.
# Code: "’"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
        if "'" in normalized or "’" in normalized:
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: normalized
# Meaning: The normalized lowercase word.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: COMMON_CONTRACTIONS
# Meaning: A set of common shortened word forms.
# Code: or
# Meaning: Requires at least one condition to be true.
# Code: "'"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "’"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
            if normalized in COMMON_CONTRACTIONS or "'" in normalized or "’" in normalized:
# Code: continue
# Meaning: Skips to the next loop iteration.
                continue

# Code: result
# Meaning: The result returned by a function.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: spell_check_word
# Meaning: Checks one word and returns its spelling status.
# Code: normalized
# Meaning: The normalized lowercase word.
        result = spell_check_word(normalized)
# Code: result
# Meaning: The result returned by a function.
# Code: "word"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: original_word
# Meaning: The word exactly as it appeared in the input.
        result["word"] = original_word
# Code: result
# Meaning: The result returned by a function.
# Code: "start"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: match
# Meaning: Finds text matching a regular expression.
# Code: start
# Meaning: Returns the match's starting position.
        result["start"] = match.start()
# Code: result
# Meaning: The result returned by a function.
# Code: "end"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: match
# Meaning: Finds text matching a regular expression.
# Code: end
# Meaning: Returns the match's ending position.
        result["end"] = match.end()
# Code: results
# Meaning: A list of results.
# Code: append
# Meaning: Adds an item to a list.
# Code: result
# Meaning: The result returned by a function.
        results.append(result)

# Code: return
# Meaning: Sends a result back to the caller.
# Code: results
# Meaning: A list of results.
    return results

# Code: print
# Meaning: Displays information in the output.
# Code: "Sentence spell checker created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Sentence spell checker created successfully!")


from wordfreq import zipf_frequency

def suggestion_frequency(candidate):
# Code: return
# Meaning: Sends a result back to the caller.
# Code: zipf_frequency
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: candidate
# Meaning: A possible corrected word.
# Code: "en"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
    return zipf_frequency(candidate, "en")

def generate_suggestions(word, max_distance=None, limit=5):
# Code: word
# Meaning: The word currently being processed.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lower
# Meaning: Converts text to lowercase.
# Code: strip
# Meaning: Removes spaces or line breaks from the beginning and end.
    word = word.lower().strip()
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: not
# Meaning: Reverses a Boolean condition.
# Code: word
# Meaning: The word currently being processed.
# Code: or
# Meaning: Requires at least one condition to be true.
# Code: isalpha
# Meaning: Checks whether all characters are letters.
    if not word or not word.isalpha():
# Code: return
# Meaning: Sends a result back to the caller.
        return []

# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: is
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: None
# Meaning: Represents the absence of a value.
    if max_distance is None:
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: word
# Meaning: The word currently being processed.
# Code: <=
# Meaning: Checks whether the left value is smaller or equal.
# Code: 4
# Meaning: A numeric value used by this calculation or setting.
# Code: else
# Meaning: Runs the alternative block.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
        max_distance = 1 if len(word) <= 4 else 2

# Code: candidates
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: spell_trie
# Meaning: The Trie containing dictionary words.
# Code: candidates_within_distance
# Meaning: Finds candidate words within an edit-distance limit.
    candidates = spell_trie.candidates_within_distance(
# Code: word
# Meaning: The word currently being processed.
# Code: max_distance
# Meaning: The largest allowed edit distance.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
        word, max_distance=max_distance
    )

# Code: ranked
# Meaning: Candidate words prepared for sorting.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
    ranked = []
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: candidate
# Meaning: A possible corrected word.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: candidates
# Meaning: A variable, function, class, module, or attribute name used by this code.
    for candidate in candidates:
# Code: distance
# Meaning: The number of edits needed to change one word into another.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: damerau_levenshtein_distance
# Meaning: Calculates edit distance and also counts adjacent letter swaps.
# Code: word
# Meaning: The word currently being processed.
# Code: candidate
# Meaning: A possible corrected word.
        distance = damerau_levenshtein_distance(word, candidate)
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: distance
# Meaning: The number of edits needed to change one word into another.
# Code: >
# Meaning: Checks whether the left value is larger.
# Code: max_distance
# Meaning: The largest allowed edit distance.
        if distance > max_distance:
# Code: continue
# Meaning: Skips to the next loop iteration.
            continue

# Code: frequency
# Meaning: A score showing how common a word is.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: suggestion_frequency
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: candidate
# Meaning: A possible corrected word.
        frequency = suggestion_frequency(candidate)
# Code: prefix_score
# Meaning: A score for the shared starting letters.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: common_prefix_length
# Meaning: Counts matching characters from the start of two words.
# Code: word
# Meaning: The word currently being processed.
# Code: candidate
# Meaning: A possible corrected word.
        prefix_score = common_prefix_length(word, candidate)

        # Drop very rare entries where a common alternative exists.
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: frequency
# Meaning: A score showing how common a word is.
# Code: <
# Meaning: Checks whether the left value is smaller.
# Code: 1.0
# Meaning: A numeric value used by this calculation or setting.
        if frequency < 1.0:
# Code: continue
# Meaning: Skips to the next loop iteration.
            continue

# Code: ranked
# Meaning: Candidate words prepared for sorting.
# Code: append
# Meaning: Adds an item to a list.
# Code: candidate
# Meaning: A possible corrected word.
# Code: distance
# Meaning: The number of edits needed to change one word into another.
# Code: frequency
# Meaning: A score showing how common a word is.
# Code: prefix_score
# Meaning: A score for the shared starting letters.
        ranked.append((candidate, distance, frequency, prefix_score))

# Code: ranked
# Meaning: Candidate words prepared for sorting.
# Code: sort
# Meaning: Sorts a list in place.
# Code: key
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lambda
# Meaning: Creates a small anonymous function.
# Code: item
# Meaning: A variable, function, class, module, or attribute name used by this code.
    ranked.sort(key=lambda item: (
# Code: item
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: 1
# Meaning: A numeric value used by this calculation or setting.
        item[1],          # smallest edit distance first
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: item
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: 2
# Meaning: A numeric value used by this calculation or setting.
        -item[2],         # common English words first
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: item
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: 3
# Meaning: A numeric value used by this calculation or setting.
        -item[3],         # preserve the original prefix
# Code: abs
# Meaning: Returns the absolute value.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: word
# Meaning: The word currently being processed.
# Code: -
# Meaning: Subtracts values or represents a negative number.
# Code: item
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
        abs(len(word) - len(item[0])),
# Code: item
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
        item[0]
    ))

# Code: return
# Meaning: Sends a result back to the caller.
# Code: candidate
# Meaning: A possible corrected word.
# Code: distance
# Meaning: The number of edits needed to change one word into another.
    return [(candidate, distance)
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: candidate
# Meaning: A possible corrected word.
# Code: distance
# Meaning: The number of edits needed to change one word into another.
# Code: _
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: ranked
# Meaning: Candidate words prepared for sorting.
# Code: limit
# Meaning: The maximum number of returned items.
            for candidate, distance, _, _ in ranked[:limit]]

# Code: def
# Meaning: Defines a function or method.
# Code: correct_sentence
# Meaning: Applies only the replacements selected by the user.
# Code: sentence
# Meaning: The input sentence.
# Code: replacements
# Meaning: The user's chosen word replacements.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: None
# Meaning: Represents the absence of a value.
def correct_sentence(sentence, replacements=None):
    # Do not automatically choose the first suggestion.
    # Only apply corrections explicitly selected by the user.
# Code: replacements
# Meaning: The user's chosen word replacements.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: or
# Meaning: Requires at least one condition to be true.
    replacements = replacements or {}
# Code: pieces
# Meaning: Parts of the original text being joined together.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
    pieces = []
# Code: last_position
# Meaning: The end position of the last processed word.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: 0
# Meaning: A numeric value used by this calculation or setting.
    last_position = 0

# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: match
# Meaning: Finds text matching a regular expression.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: WORD_PATTERN
# Meaning: The regular expression used to find words in text.
# Code: finditer
# Meaning: Finds every regex match in text.
# Code: sentence
# Meaning: The input sentence.
    for match in WORD_PATTERN.finditer(sentence):
# Code: original
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: match
# Meaning: Finds text matching a regular expression.
# Code: group
# Meaning: Returns the matched text.
        original = match.group()
# Code: replacement
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: replacements
# Meaning: The user's chosen word replacements.
# Code: get
# Meaning: Gets a dictionary value safely.
# Code: original
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: lower
# Meaning: Converts text to lowercase.
        replacement = replacements.get(original, replacements.get(original.lower(), original))

# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: original
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: isupper
# Meaning: Checks whether all letters are uppercase.
        if original.isupper():
# Code: replacement
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: upper
# Meaning: Converts text to uppercase.
            replacement = replacement.upper()
# Code: elif
# Meaning: Checks another condition when the previous one was false.
# Code: original
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: istitle
# Meaning: Checks title-style capitalization.
        elif original.istitle():
# Code: replacement
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: capitalize
# Meaning: Makes the first character uppercase.
            replacement = replacement.capitalize()

# Code: pieces
# Meaning: Parts of the original text being joined together.
# Code: append
# Meaning: Adds an item to a list.
# Code: sentence
# Meaning: The input sentence.
# Code: last_position
# Meaning: The end position of the last processed word.
# Code: match
# Meaning: Finds text matching a regular expression.
# Code: start
# Meaning: Returns the match's starting position.
        pieces.append(sentence[last_position:match.start()])
# Code: pieces
# Meaning: Parts of the original text being joined together.
# Code: append
# Meaning: Adds an item to a list.
# Code: replacement
# Meaning: A variable, function, class, module, or attribute name used by this code.
        pieces.append(replacement)
# Code: last_position
# Meaning: The end position of the last processed word.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: match
# Meaning: Finds text matching a regular expression.
# Code: end
# Meaning: Returns the match's ending position.
        last_position = match.end()

# Code: pieces
# Meaning: Parts of the original text being joined together.
# Code: append
# Meaning: Adds an item to a list.
# Code: sentence
# Meaning: The input sentence.
# Code: last_position
# Meaning: The end position of the last processed word.
    pieces.append(sentence[last_position:])
# Code: return
# Meaning: Sends a result back to the caller.
# Code: ""
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: join
# Meaning: Combines list items into one string.
# Code: pieces
# Meaning: Parts of the original text being joined together.
    return "".join(pieces)

# Code: print
# Meaning: Displays information in the output.
# Code: "Manual correction function created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Manual correction function created successfully!")
# Code: print
# Meaning: Displays information in the output.
# Code: "Example:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: correct_sentence
# Meaning: Applies only the replacements selected by the user.
# Code: "I like applle."
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "applle"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: "apple"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Example:", correct_sentence("I like applle.", {"applle": "apple"}))
# Code: print
# Meaning: Displays information in the output.
# Code: "No replacements selected:"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: correct_sentence
# Meaning: Applies only the replacements selected by the user.
# Code: "I like applle."
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("No replacements selected:", correct_sentence("I like applle."))


# Code: def
# Meaning: Defines a function or method.
# Code: spell_check_text
# Meaning: Checks a complete paragraph or text.
# Code: text
# Meaning: The input paragraph or text.
def spell_check_text(text):
# Code: word_results
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: spell_check_sentence
# Meaning: Checks words found in a sentence.
# Code: text
# Meaning: The input paragraph or text.
    word_results = spell_check_sentence(text)
# Code: mistakes
# Meaning: The list of words marked as possible spelling mistakes.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
    mistakes = [
# Code: result
# Meaning: The result returned by a function.
# Code: for
# Meaning: Repeats a block for each item in a sequence.
# Code: in
# Meaning: Checks membership or iterates through a sequence.
# Code: word_results
# Meaning: A variable, function, class, module, or attribute name used by this code.
        result for result in word_results
# Code: if
# Meaning: Runs a block only when a condition is true.
# Code: result
# Meaning: The result returned by a function.
# Code: "status"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: ==
# Meaning: Checks whether two values are equal.
# Code: "Possible spelling mistake"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
        if result["status"] == "Possible spelling mistake"
    ]

    # Keep the original paragraph unchanged until the user chooses corrections.
# Code: return
# Meaning: Sends a result back to the caller.
    return {
# Code: "original_text"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: text
# Meaning: The input paragraph or text.
        "original_text": text,
# Code: "corrected_text"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: text
# Meaning: The input paragraph or text.
        "corrected_text": text,
# Code: "total_words"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: WORD_PATTERN
# Meaning: The regular expression used to find words in text.
# Code: findall
# Meaning: Returns all regex matches.
# Code: text
# Meaning: The input paragraph or text.
        "total_words": len(WORD_PATTERN.findall(text)),
# Code: "mistake_count"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: len
# Meaning: Returns the number of items or characters.
# Code: mistakes
# Meaning: The list of words marked as possible spelling mistakes.
        "mistake_count": len(mistakes),
# Code: "mistakes"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: mistakes
# Meaning: The list of words marked as possible spelling mistakes.
        "mistakes": mistakes
    }

# Code: print
# Meaning: Displays information in the output.
# Code: "Complete spell checker engine created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Complete spell checker engine created successfully!")



from flask import Flask, request, jsonify
import os
import json
import firebase_admin
from firebase_admin import credentials, db



firebase_ready = False

firebase_config = os.environ.get("FIREBASE_SERVICE_ACCOUNT")

if firebase_config:
    try:
        service_account_info = json.loads(firebase_config)
        cred = credentials.Certificate(service_account_info)

        if not firebase_admin._apps:
            firebase_admin.initialize_app(cred, {
                "databaseURL": "https://smartspell-cloud-computing-default-rtdb.asia-southeast1.firebasedatabase.app"
            })

        firebase_ready = True
        print("Firebase connection initialized successfully!")
    except Exception as error:
        print("Firebase initialization failed:", error)
else:
    print("Firebase credentials not configured. Cloud word storage is unavailable.")



# Code: HTML document structure (DOCTYPE, html, head, body)
# Meaning: Declares the webpage and its main sections.
# Code: meta, title, section, button, textarea, id, class, href, onclick
# Meaning: Defines page information, content, controls, element identifiers, styling hooks, links, and click actions.

html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SpellChecker | Muhammad Imran Noor </title>
</head>
<body>
<header class="site-header">
  <a class="brand" href="#home"><span class="logo">✓</span><span><b>SmartSpell</b><small>Trie &amp; Hash Table Based Spell Checker</small></span></a>

  <nav>
    <a href="#home">Home</a>
    <a href="#about">About</a>
    <a href="#features">Features</a>
    <a href="#how">How It Works</a>
    <button class="btn" onclick="addWord()">Add Word</button>
  </nav>
</header>

<section class="hero" id="home">
 <div class="hero-copy">
 <p class="eyebrow">SMARTER SPELLING STARTS HERE</p>
 <h1>Write with Confidence.<br><span>Every Word Matters.</span></h1>
 <p>Detect and correct spelling mistakes using advanced data structures — Trie and Hash Table.</p>
 <a class="btn" href="#checker">Start Checking →</a>
 <a class="btn outline" href="#about">Learn More</a>
 </div>
 <div class="hero-art"><div class="paper">▰<br>▰<br>▰<br><strong>✓</strong></div></div>
 <div class="hero-features">
 <div>🌳 <b>Trie</b><small>Prefix-based suggestions</small></div>
 <div>▤ <b>Hash Table</b><small>Fast lookup &amp; storage</small></div>
 <div>⚡ <b>Edit Distance</b><small>Find similar words</small></div>
 </div>
</section>

<main>
<section id="checker" class="checker-section">
 <div class="section-heading">
 <h2>Spell Checker</h2>
 <p>Enter a sentence or paragraph to find possible spelling mistakes.</p>
 </div>

 <div class="panel">
 <h3>✎ Check your writing</h3>
 <textarea id="inputText" placeholder="Start typing or paste your text here...">I am learning programming and data strutures. This website is amazing for students.</textarea>

 <div class="toolbar">
 <div class="stats">Words: <b id="wordCount">0</b> &nbsp; Correct: <b id="correctCount">—</b> &nbsp; Incorrect: <b id="wrongCount">—</b></div>
 <div>
 <button class="btn outline" onclick="clearText()">Clear</button>
 <button class="btn" id="checkBtn" onclick="checkSpelling()">⌕ Check Spelling</button>
 </div>
 </div>

 <div id="results" hidden>
   <h3 class="issue-title">⚠ Issues Found</h3>
   <p class="hint">Choose a suggestion for each incorrect word. Your choices will be combined when you press Correct Text.</p>
   <div id="issueList"></div>
   <div class="correct-actions">
   <button class="btn" id="correctTextBtn" onclick="showCorrectedText()">Correct Text</button>
   </div>

   <section id="correctedPanel" class="corrected-panel" hidden>
     <h3>Complete Corrected Paragraph</h3>
     <p id="correctedText" class="corrected-text"></p>
     <button class="btn outline" onclick="useCorrectedText()">Use Corrected Text</button>
   </section>
 </div>
 </div>
</section>

<section id="about" class="about-section">
 <div>
 <p class="eyebrow dark">ABOUT SMARTSPELL</p>
 <h2>Better Writing.<br>Brighter Ideas.</h2>
 <p>SmartSpell is an intelligent spell checker that uses Trie and Hash Table data structures to provide fast word lookup and useful spelling suggestions.</p>
 </div>

 <div class="ownership">
 <div class="trophy">🏆</div>
 <h2>Project Ownership</h2>
 <p>Owned and created by</p>
 <strong>Muhammad Imran Noor</strong>
 <small>Thank you for using SmartSpell!</small>
 </div>
</section>

<section id="features">
 <div class="section-heading"><h2>Key Features</h2></div>
 <div class="feature-grid">
 <article>
 <h3>🌳 Trie Suggestions</h3>
 <p>Searches nearby words without requiring the typo to start with the same letters.</p>
 </article>
 <article>
 <h3>▤ Hash Table</h3>
 <p>Fast dictionary lookup to identify words in the loaded dictionary.</p>
 </article>
 <article>
 <h3>⚡ Edit Distance</h3>
 <p>Ranks possible corrections using edit distance and English word frequency.</p>
 </article>
 </div>
</section>

<section id="how" class="how">
 <h2>How It Works</h2>
 <p>1. Input your text</p>
 <p>2. Detect possible spelling errors</p>
 <p>3. Review suggestions and choose corrections</p>
</section>
</main>

<footer>
© 2026 SmartSpell. Built with ♥ for better writing.<br>
<b>Owned and created by Muhammad Imran Noor </b>
</footer>

</body>
</html>
"""

# Code: print
# Meaning: Displays information in the output.
print("HTML structure created successfully!")


# Code: CSS selectors and declarations
# Meaning: Select webpage elements and set their layout, colors, spacing, borders, and text styles.
# Code: :root, --custom-properties, @media
# Meaning: Define reusable style variables and responsive rules for different screen sizes.
css_code = """
<style>
:root{--ink:#4a1010;
--muted:#8c6262;
--red:#2563eb;
--white:#fb7185;
--line:#f5dada;
--bg:#fff5f5;
}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:Arial,sans-serif;color:var(--ink);background:var(--bg)}
.site-header{min-height:74px;background:#fff;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:12px 5%;gap:16px;flex-wrap:wrap}
.brand{display:flex;gap:11px;align-items:center;color:var(--ink);text-decoration:none;font-size:20px}.brand small{display:block;font-size:10px;color:var(--muted);margin-top:3px}.logo{width:42px;height:42px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(140deg,#12b88f,#08775f);color:white;font-size:27px}
nav{display:flex;align-items:center;gap:22px;flex-wrap:wrap}nav a{color:var(--ink);text-decoration:none;font-size:13px;font-weight:bold}
.btn{display:inline-block;
border:0;
border-radius:10px;
padding:12px 17px;
background:#2563eb;
color:#ffffff;
text-decoration:none;
font-weight:bold;
cursor:pointer;}.outline{background:#fff;color:var(--ink);border:1px solid #cbd8e2}
.hero{background:radial-gradient(ellipse at 80% 80%,#0f9d7c 0,transparent 35%),linear-gradient(120deg,#061f32,#073e45 70%,#08745e);color:white;padding:55px 6%;display:grid;grid-template-columns:1.2fr .8fr;gap:24px;align-items:center}
.hero-copy h1{font-size:clamp(38px,5vw,58px);line-height:1.08;margin:12px 0}.hero-copy h1 span{color:#50e2bd}.hero-copy>p:not(.eyebrow){color:#e0eff0;line-height:1.6;font-size:17px;max-width:590px}.eyebrow{color:#65ebc8;font-size:12px;font-weight:bold;letter-spacing:2px}.eyebrow.dark{color:var(--green)}
.hero-art{display:grid;place-items:center;min-height:220px}.paper{width:180px;height:205px;border-radius:18px;background:#f5fbff;color:#55aee9;padding:25px;line-height:2.3;font-size:24px;transform:rotate(7deg);box-shadow:0 20px 40px #00131e77}.paper strong{float:right;background:#16c995;color:white;border-radius:50%;padding:8px 14px;font-size:35px}
.hero-features{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.hero-features div{background:#effffb;color:#10243a;border-radius:14px;padding:17px;font-size:19px}.hero-features small{display:block;font-size:12px;margin-left:32px;color:#516679}
main{max-width:1120px;margin:42px auto;padding:0 20px}.section-heading{text-align:center;margin-bottom:20px}.section-heading h2{font-size:28px;margin:0 0 7px}.section-heading p{color:var(--muted)}
.panel{background:white;border:1px solid var(--line);border-radius:18px;padding:22px;box-shadow:0 10px 30px #15354d0b}.panel textarea{width:100%;min-height:145px;resize:vertical;border:1px solid #d8e1e9;border-radius:12px;padding:16px;font:16px/1.6 Arial;color:var(--ink)}
.toolbar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-top:13px}.stats{font-size:13px;color:var(--muted)}.stats b{color:var(--ink)}
.issue-title{color:#b4233b}.issue{background:#fff7f8;border:1px solid #f1d7dc;border-radius:12px;padding:14px;margin:10px 0}.wrong{color:#b4233b;font-weight:bold}.suggestions{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}.suggestion{border:1px solid #bde8d9;background:#e9fbf4;color:#086d52;border-radius:18px;padding:8px 12px;cursor:pointer;font-weight:bold}.hint{color:var(--muted);font-size:12px}.empty{background:#eafaf3;color:#087653;padding:15px;border-radius:10px}
.about-section{display:grid;grid-template-columns:1fr 1fr;gap:25px;align-items:center;margin:55px 0}.about-section p{line-height:1.65;color:var(--muted)}.ownership{background:#e6fbf4;border:1px solid #6fe0bd;border-radius:18px;padding:28px;text-align:center}.ownership .trophy{font-size:42px}.ownership strong{display:block;background:#063c3e;color:white;border-radius:14px;padding:16px;font-size:clamp(18px,3vw,27px)}.ownership small{display:block;margin-top:20px;font-style:italic}
.feature-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.feature-grid article,.how{background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px}.feature-grid p,.how p{color:var(--muted);line-height:1.5}
footer{margin-top:45px;background:#061f32;color:white;text-align:center;padding:22px;line-height:1.8}
@media(max-width:720px){.hero{grid-template-columns:1fr}.hero-art{display:none}.hero-features,.feature-grid,.about-section{grid-template-columns:1fr}.site-header{align-items:flex-start}nav{gap:12px}}
.suggestion.selected{background:#087653;color:#fff;border-color:#087653;box-shadow:0 0 0 2px #b8ead8}
.correct-actions{margin-top:16px}.corrected-panel{margin-top:16px;padding:16px;border:1px solid #bde8d9;border-radius:12px;background:#f0fcf7}
.corrected-panel h3{margin-top:0}.corrected-text{white-space:pre-wrap;line-height:1.7;color:var(--ink)}
</style>
"""
# Code: print
# Meaning: Displays information in the output.
# Code: "CSS styling created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("CSS styling created successfully!")


# Code: const, let, function, async, await
# Meaning: Declare variables and reusable actions; async/await handles operations that finish later.
# Code: document, addEventListener, fetch, JSON.stringify, response.json
# Meaning: Access webpage elements, react to events, send requests, and exchange JSON data.
# Code: if, forEach, try, catch
# Meaning: Make decisions, repeat actions, and handle errors.
js_code = """
<script>
const inputText = document.getElementById("inputText");
const wordCount = document.getElementById("wordCount");
let selectedCorrections = {};
let lastCheckedText = "";

function updateWordCount() {
  wordCount.textContent = (inputText.value.match(/[A-Za-z]+(?:['’][A-Za-z]+)?/g) || []).length;
}
inputText.addEventListener("input", updateWordCount);
updateWordCount();

async function checkSpelling() {
  const text = inputText.value;
  if (!text.trim()) { alert("Please enter some text!"); return; }

  const button = document.getElementById("checkBtn");
  const results = document.getElementById("results");
  const issueList = document.getElementById("issueList");
  button.disabled = true;
  button.textContent = "Checking...";

  try {
    const response = await fetch("/check", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({text})
    });
    if (!response.ok) throw new Error("API request failed");
    const data = await response.json();

    lastCheckedText = text;
    selectedCorrections = {};
    document.getElementById("correctedPanel").hidden = true;
    wordCount.textContent = data.total_words;
    document.getElementById("correctCount").textContent = data.total_words - data.mistake_count;
    document.getElementById("wrongCount").textContent = data.mistake_count;
    issueList.replaceChildren();
    results.hidden = false;

    if (data.mistakes.length === 0) {
      const ok = document.createElement("div");
      ok.className = "empty";
      ok.textContent = "✓ No spelling mistakes found in the loaded dictionary!";
      issueList.appendChild(ok);
    }

    data.mistakes.forEach(item => {
      const card = document.createElement("div");
      card.className = "issue";
      const heading = document.createElement("div");
      const wrong = document.createElement("span");
      wrong.className = "wrong";
      wrong.textContent = item.word + " → ";
      const label = document.createElement("span");
      label.className = "hint";
      label.textContent = "Possible spelling mistake";
      heading.append(wrong, label);
      card.appendChild(heading);

      const choices = document.createElement("div");
      choices.className = "suggestions";
      if (!item.suggestions.length) {
        const none = document.createElement("span");
        none.className = "hint";
        none.textContent = "No close suggestion found. Check the word or add it to your dictionary.";
        choices.appendChild(none);
      }

      item.suggestions.forEach(pair => {
        const candidate = pair[0];
        const distance = pair[1];
        const suggestionButton = document.createElement("button");
        suggestionButton.className = "suggestion";
        suggestionButton.textContent = candidate;
        suggestionButton.title = "Edit distance: " + distance;
        suggestionButton.addEventListener("click", () => {
          const key = item.start + ":" + item.end;
          selectedCorrections[key] = {start:item.start, end:item.end, word:item.word, replacement:candidate};
          choices.querySelectorAll(".suggestion").forEach(btn => btn.classList.remove("selected"));
          suggestionButton.classList.add("selected");
          document.getElementById("correctedPanel").hidden = true;
        });
        choices.appendChild(suggestionButton);
      });

      const addButton = document.createElement("button");
      addButton.className = "btn outline";
      addButton.textContent = "Add Word";
      addButton.addEventListener("click", () => addWord(item.word));
      choices.appendChild(addButton);
      card.appendChild(choices);
      issueList.appendChild(card);
    });
  } catch (error) {
    issueList.textContent = "Error connecting to SmartSpell. Check that the Colab server is running.";
    results.hidden = false;
  } finally {
    button.disabled = false;
    button.textContent = "⌕ Check Spelling";
  }
}

function showCorrectedText() {
  const replacements = Object.values(selectedCorrections).sort((a,b) => b.start - a.start);
  let corrected = lastCheckedText;
  replacements.forEach(item => {
    corrected = corrected.slice(0, item.start) + item.replacement + corrected.slice(item.end);
  });
  document.getElementById("correctedText").textContent = corrected;
  document.getElementById("correctedPanel").hidden = false;
}

function useCorrectedText() {
  inputText.value = document.getElementById("correctedText").textContent;
  updateWordCount();
  document.getElementById("correctedPanel").hidden = true;
}

async function addWord(existingWord = "") {
  const word = existingWord || prompt("Enter a word to add to your session dictionary:");
  if (!word) return;
  try {
    const response = await fetch("/add-word", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({word})
    });
    const data = await response.json();
    alert(data.message);
    if (data.success) checkSpelling();
  } catch (error) {
    alert("Could not add the word. Check the server connection.");
  }
}

function clearText() {
  inputText.value = "";
  selectedCorrections = {};
  lastCheckedText = "";
  updateWordCount();
  document.getElementById("results").hidden = true;
  document.getElementById("correctedPanel").hidden = true;
  document.getElementById("correctCount").textContent = "—";
  document.getElementById("wrongCount").textContent = "—";
}
</script>
"""
# Code: print
# Meaning: Displays information in the output.
# Code: "JavaScript code created successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("JavaScript code created successfully!")


# Add the CSS to the HTML head and JavaScript before the closing body tag.
# Code: full_html
# Meaning: The complete HTML page sent by Flask.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: html_code
# Meaning: The HTML page source stored as text.
# Code: replace
# Meaning: Replaces matching text.
# Code: "</head>"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: css_code
# Meaning: The CSS styling source stored as text.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: "\n</head>"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
full_html = html_code.replace("</head>", css_code + "\n</head>")
# Code: full_html
# Meaning: The complete HTML page sent by Flask.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: replace
# Meaning: Replaces matching text.
# Code: "</body>"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: js_code
# Meaning: The JavaScript behavior source stored as text.
# Code: +
# Meaning: Adds values or joins sequences.
# Code: "\n</body>"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
full_html = full_html.replace("</body>", js_code + "\n</body>")

# Update the Flask homepage route created in Step 7.3.
# Code: app
# Meaning: The Flask application object.
# Code: view_functions
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: "home"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: lambda
# Meaning: Creates a small anonymous function.
# Code: render_template_string
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: full_html
# Meaning: The complete HTML page sent by Flask.
# Homepage is defined below after Flask app initialization.

# Code: print
# Meaning: Displays information in the output.
# Code: "HTML, CSS and JavaScript combined successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("HTML, CSS and JavaScript combined successfully!")
# Code: print
# Meaning: Displays information in the output.
# Code: "Flask homepage updated successfully!"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Flask homepage updated successfully!")
# Code: print
# Meaning: Displays information in the output.
# Code: "Website title: SmartSpell"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Website title: SmartSpell")
# Code: print
# Meaning: Displays information in the output.
# Code: "Owned and created by Muhammad Imran Noor"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
print("Owned and created by Muhammad Imran Noor")



app = Flask(__name__)

@app.route("/")
def home():
    return full_html


def check_text_api():
# Code: data
# Meaning: Data received from an HTTP request.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: request
# Meaning: Provides details about the incoming web request.
# Code: get_json
# Meaning: Reads JSON data from a request.
# Code: silent
# Meaning: A variable, function, class, module, or attribute name used by this code.
# Code: True
# Meaning: Boolean value meaning yes or on.
# Code: or
# Meaning: Requires at least one condition to be true.
    data = request.get_json(silent=True) or {}
# Code: text
# Meaning: The input paragraph or text.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: str
# Meaning: Converts a value to text.
# Code: data
# Meaning: Data received from an HTTP request.
# Code: get
# Meaning: Gets a dictionary value safely.
# Code: "text"
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: ""
# Meaning: A text value (string) used as a message, setting, pattern, or data.
# Code: 10000
# Meaning: A numeric value used by this calculation or setting.
    text = str(data.get("text", ""))[:10000]
# Code: result
# Meaning: The result returned by a function.
# Code: =
# Meaning: Assigns the value on the right to the name on the left.
# Code: spell_check_text
# Meaning: Checks a complete paragraph or text.
# Code: text
# Meaning: The input paragraph or text.
    result = spell_check_text(text)
# Code: return
# Meaning: Sends a result back to the caller.
# Code: jsonify
# Meaning: Converts data into a JSON response.
# Code: result
# Meaning: The result returned by a function.
    return jsonify(result)


app.add_url_rule("/check", "check_text_api", check_text_api, methods=["POST"])



def load_cloud_words():
    if not firebase_ready:
        return 0

    cloud_words = db.reference("smartspell_dictionary").get() or {}
    added_count = 0

    for word in cloud_words:
        word = str(word).strip().lower()
        if word and word.isalpha() and not spell_hash_table.search(word):
            dictionary_words.append(word)
            dictionary_word_set.add(word)
            spell_hash_table.insert(word)
            spell_trie.insert(word)
            added_count += 1

    generate_suggestions.cache_clear()
    print("Firebase cloud words loaded:", added_count)
    return added_count

load_cloud_words()



@app.route("/add-word", methods=["POST"])
def add_word_api():
    if not firebase_ready:
        return jsonify(success=False, message="Firebase is not connected."), 503

    data = request.get_json(silent=True) or {}
    word = str(data.get("word", "")).strip().lower()

    if not word or not word.isalpha() or len(word) > 40:
        return jsonify(success=False, message="Enter a valid alphabetic word (maximum 40 letters)."), 400

    try:
        db.reference("smartspell_dictionary").child(word).set({
            "word": word,
            "source": "user_added"
        })

        if not spell_hash_table.search(word):
            dictionary_words.append(word)
            dictionary_word_set.add(word)
            spell_hash_table.insert(word)
            spell_trie.insert(word)
            generate_suggestions.cache_clear()

        return jsonify(success=True, message=f'"{word}" added to the Firebase cloud dictionary.')
    except Exception as error:
        print("Firebase word save failed:", error)
        return jsonify(success=False, message="Could not save the word to Firebase."), 500



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
