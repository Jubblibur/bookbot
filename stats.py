# stats.py
def sort_on(d):
	return d["num"]

def chars_dict_to_sorted_list(num_chars_dict):
	sorted_list = []
	for ch in num_chars_dict:
		sorted_list.append({"char": ch, "num": num_chars_dict[ch]})
	sorted_list.sort(reverse=True, key=sort_on)
	return sorted_list

def get_book_text(path):
	with open(path) as f:
		file_contents = f.read()

	return file_contents

def get_num_words(text):
	words = text.split()
	return len(words)

def get_num_letters(file_contents):
	char_count_dict = {}
	for i in file_contents:
		lower_case = i.lower()
		if lower_case not in char_count_dict:
			char_count_dict[lower_case] = 1
		else:
			char_count_dict[lower_case] += 1
	return char_count_dict
