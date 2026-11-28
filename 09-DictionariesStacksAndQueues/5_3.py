translations = {
    'computer': 'komputer',
    'mouse': 'myszka',
    'keyboard': 'klawiatura',
    'printer': 'drukarka'
}

word = input('Enter a word in English: ').strip().lower()

if word in translations:
    print(word, '->', translations[word])
else:
    print('Translation of the word', word, 'is unavailable.')
