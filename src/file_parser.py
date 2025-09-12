from tree_sitter_languages import get_parser

from class_parser import ClassParser
from utils import file_to_bytes, text
import utils


class FileParser:

    def __init__(self, file_path):
        self.file_path = file_path

    def parse(self):
        self.code_bytes = file_to_bytes(self.file_path)
        self.parser = get_parser("cpp")
        self.tree = self.parser.parse(self.code_bytes)
        self.root = self.tree.root_node

        representations = []
        self.class_nodes = []
        self.prefix = ""
        self.get_classes(self.root)
        for class_node in self.class_nodes:
            class_parser = \
                ClassParser(self.code_bytes, self.tree, class_node, self.prefix)
            representation = class_parser.parse()
            if representation is not None:
                representations.append(representation)
        return representations


    def get_classes(self, node):
        '''
        Add the nodes that is a class in the file.
        But, excludes classes that occur within a class.
        '''
        if node.type == 'class_specifier':
            self.class_nodes.append(node)
            return
        
        elif node.type == 'namespace_definition':
            name_node =\
                utils.get_first_child_of_type(node, 'namespace_identifier')
            name = utils.text(self.code_bytes, name_node)
            self.prefix = self.prefix + '_' + name

        for child in node.children:
            self.get_classes(child)