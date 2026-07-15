def count_specific_word(search_string,search_word):
    words_list = search_string.split()
    count = words_list.count(search_word)
    print(count)

def identify_most_common_word(str):
    word_list = str.split()
    counted_words = []
    word_dict = {}
    for word in word_list :
        if word not in counted_words:
            count= word_list.count(word)
            word_dict[word] = count
            counted_words.append(word)
    highest_value_word = max(word_dict, key=word_dict.get)
    print(highest_value_word)

def calculate_average_word_length(text_str):
    if not text_str.strip():
        return 0
        
    word_list = text_str.split()
    total_letters = 0
    
    for word in word_list:
        cleaned_word = "".join(char for char in word if char.isalnum())
        total_letters += len(cleaned_word)
    average_word_length = total_letters / len(word_list)
    print(average_word_length)

def count_paragraphs(text_str):
    if not text_str.strip():
        return 1
    paragraph_list = text_str.split("\n\n")
    valid_paragraphs = []
    for paragraph in paragraph_list:
        if paragraph.strip():  
            valid_paragraphs.append(paragraph)
    paragraph_count = len(valid_paragraphs)
    print(paragraph_count)


def count_sentences(text_str):
    if not text_str.strip():
        return 1
    sentence_count = 0
    for char in text_str:
        if char in ['.', '!', '?']:
            sentence_count += 1
    if sentence_count == 0 and text_str.strip():
        sentence_count = 1
    print(sentence_count)