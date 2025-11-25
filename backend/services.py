class TrieNode():
    def __init__(self):
        self.children = {}
        self.end_of_word = False

class Trie():
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.end_of_word = True

    def search(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.end_of_word

    def autocomplete(self, prefix):
        node = self.root

        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        results = []
        self._find_words(node, prefix, results)
        return results

    def _find_words(self, node: TrieNode, prefix, results: list):
        if node.end_of_word:
            results.append(prefix)

        for char, child_node in node.children.items():
            self._find_words(child_node, prefix + char, results)



