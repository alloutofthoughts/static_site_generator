from textnode import TextNode, TextType
from htmlnode import HTMLNode

def main():
    node = TextNode(text = "This is some anchor text", text_type = TextType.LINK, url = "https://www.boot.dev")
    print(node)
    htmlnode = HTMLNode(tag = "h1", value = "This is a header", 
                        children = None, props = {"h1": "This is a header", 
                                                  "p": "This is a test"})
    print(htmlnode)
    print(htmlnode.props_to_html())
    
if __name__ == "__main__":
    main()
