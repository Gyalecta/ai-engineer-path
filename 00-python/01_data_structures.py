# list = [1, 2, 3] # ordered, modifiable
# tuple = (1, 2, 3) # ordered, unmodifiable
# dict = {"name": "Domenico", "age": 21} # key-value pairs
# set = {1, 2, 3} # unordered, unique values

# Searching in a dictionary or a set is fast (O(1), it's a hash table).
# Searching in a list means iterating through the list (O(n)), which is slower.
# When calling an LLM via an API, the messages are gonna be a list of dictionaries:

"""
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Who won the world series in 2020?"}
]
"""

# Exercise A: modify the "add" function so that in every call without a list, it creates a new list and adds the value to it. If a list is provided, it should add the value to that list.
def add(x, items=None):
    if items is None: 
        items = []
    items.append(x)
    return items

print(add(1))
print(add(2))


# Exercise B: defined list of words to add: words = ["rag", "agente", "rag", "llm", "agente", "rag"]
# Print the list without duplicates, and build a dictionary that counts how often a word appears

def count_words(words):
    unique_words = set(words)

    dictionary = {}

    for word in words:
        if word in dictionary: 
            dictionary[word] += 1
        else:
            dictionary[word] = 1

    return unique_words, dictionary

words = ["rag", "agente", "rag", "llm", "agente", "rag"]
print(count_words(words))