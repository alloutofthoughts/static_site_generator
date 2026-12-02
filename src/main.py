from copy_static import copy_static
from generate_page import generate_pages_recursive

def main():

	static: str = "./static"
	public: str = "./public"
	content: str = "./content"
	template: str = "./template.html"

	copy_static(static, public)
	print(f"Success: all items from {static} copied to {public}")

	
	generate_pages_recursive(content, template, public)
	print("Succes: website build!")

if __name__ == "__main__":
	main()
