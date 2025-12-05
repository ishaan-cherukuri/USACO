#https://usaco.org/index.php?page=viewproblem2&cpid=1205

def can_spell_word(block_dict, word):
    def backtrack(word, index, used_blocks):
        if index == len(word):
            return True
        
        letter = word[index]
        
        for block in block_dict[letter]:
            if block not in used_blocks:
                used_blocks.add(block)

                if backtrack(word, index + 1, used_blocks):
                    return True
                used_blocks.remove(block)
        
        return False

    if backtrack(word, 0, set()):
        return "YES"
    else:
        return "NO"
    
n = int(input())
cube = []
for i in range(4):
    cube.append(input())

for i in range(n):
    word = input()
    words = {letter : 0 for letter in word}

    for letter in words:
        outcomes = []
        for i in range(4):

            if letter in cube[i]:
                outcomes.append(i)

        words[letter] = outcomes

    print(can_spell_word(words, word))