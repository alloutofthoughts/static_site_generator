import sys
from copy_static import copy_static
from generate_page import generate_pages_recursive

def main():

	base_path: str = sys.argv[1]
	static: str = "./static"
	docs: str = "./docs"
	content: str = "./content"
	template: str = "./template.html"

	copy_static(static, docs)
	print(f"Success: all items from {static} copied to {docs}")

	
	generate_pages_recursive(base_path, content, template, docs)
	print("Succes: website build!")

if __name__ == "__main__":
	main()
