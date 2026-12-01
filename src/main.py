from copy_static import copy_static
from generate_page import generate_page

def main():

	static: str = "./static"
	public: str = "./public"
	content: str = "./content/index.md"
	template: str = "./template.html"
	dest_path: str = "./public/index.html"

	copy_static(static, public)
	print(f"Success: all items from {static} copied to {public}")
	
	generate_page(content, template, dest_path)
	print(f"Succes: generated page from {content} using {template} to {dest_path}")

if __name__ == "__main__":
	main()
