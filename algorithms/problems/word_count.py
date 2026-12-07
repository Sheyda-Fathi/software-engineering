def word_count(sentence):
    '''find the one missing number in a list of [ 1 to n+1]'''
    words = sentence.split()
    counts={}
    for w in words:
        w = w.lower()
        if w in counts:
            counts[w]+=1
        else:
            counts[w]=1
    return counts



assert word_count("the cat and the dog") == {"the": 2, "cat": 1, "and": 1, "dog": 1}
assert word_count("a a a b") == {"a": 3, "b": 1}
assert word_count("") == {}
assert word_count("Hello hello HELLO") == {"hello": 3}
print('ok')
