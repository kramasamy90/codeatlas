import sys

from file_parser import FileParser
from mermaid_renderer import MermaidRenderer as Renderer

edges = []


if __name__ == '__main__':

    if len(sys.argv) <= 1:
        raise ValueError("Number of input argument should be greater that 0")
    
    representations = []

    for file_path in sys.argv[1:]:
        print(f"Parsing: {file_path}")
        file_parser = FileParser(file_path)
        representations.extend(file_parser.parse())
    
    # Print all parsed class representations (if any)
    if not representations:
        print("No class representations found.")
    else:
        for representation in representations:
            print(representation)
