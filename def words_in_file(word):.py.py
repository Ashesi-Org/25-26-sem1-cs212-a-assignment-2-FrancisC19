def words_in_file(word):
    for line in open("words.txt"):
        word=line.strip
    if word == 'E' or word == 'e':
        print('This word has an "e"')