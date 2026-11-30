from textnode import TextNode, TextType
from htmlnode import HTMLNode
from copy_static import copy_static

def main():

	src: str = "./static"
	dst: str = "./public"

	copy_static(src, dst)
	print(f"Success: all items from {src} copied to {dst}")

if __name__ == "__main__":
	main()
