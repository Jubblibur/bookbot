# main.py
import sys
from stats import get_num_words, get_num_letters, chars_dict_to_sorted_list, get_book_text

n = len(sys.argv)

if n != 2:
	print("Usage: python3 main.py <path_to_book>")
	sys.exit(1)

def main():
	book_path = sys.argv[1]
	text = get_book_text(book_path)
	num_words = get_num_words(text)
	chars_dict = get_num_letters(text)
	chars_sorted_list = chars_dict_to_sorted_list(chars_dict)
	print_report(book_path, num_words, chars_sorted_list)

def print_report(book_path, num_words, chars_sorted_list):
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {book_path}...")
	print("----------- Word Count -----------")
	print(f"Found {num_words} total words")
	print("-------- Character Count --------")
	for item in chars_sorted_list:
		if not item["char"].isalpha():
			continue
		print(f"{item['char']}: {item['num']}")

	print("============== END =============")

main()
