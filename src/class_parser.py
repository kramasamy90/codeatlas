from tree_sitter_languages import get_parser

import utils

class ClassParser:

    '''
        Return a representation of the class in the format of a dict.

        'type' -> 'class'
        'name' -> class name
        'members' -> dict of form {id: name}
        'methods' -> list of methods
        'interactions' -> (id1 -> id2)

    '''

    def __init__(self, code_bytes, tree, root, prefix=""):
        '''
        @arg code_bytes : Code in bytes, rather that text.
        @arg tree : Tree object from tree-sitter
        @arg root : Root node of the class (class_specifier)
        @arg prefix : Prefix to add to the id of the class like namespace/scope.
        '''

        self.code_bytes = code_bytes
        self.tree = tree
        self.root = root
        self.prefix = prefix
        self.representation = {'type': 'class',
                                'id': "",
                                'name': "",
                                'vars': {},
                                'methods': [],
                                'interactions': []}
    

    def parse(self):

        # Get class name and id.
        name_node = utils.get_first_child_of_type(self.root, 'type_identifier')

        # The below is edge case that happens when there is 
        # template instantiation. 
        # TODO:Handle this case better.
        if name_node is None:
            return None

        self.class_name = utils.text(self.code_bytes, name_node)
        self.representation['name'] = self.class_name
        self.class_id = self.prefix + "_" + self.representation['name']
        self.representation['id'] = self.class_id

        # Get member vars and methods.
        self.member_list_node = \
            utils.get_first_child_of_type(self.root, 'field_declaration_list')
        self._add_class_vars()
        
        # Add class variables.
        # Get interactions.

        return self.representation


    ## Methods related to parsing variables.

    def _is_var(self, node):
        if node.type != 'field_declaration':
            return False
        for child in node.children:
            if child.type == 'field_identifier' \
                                            or child.type == 'primitive_type':
                return True
        return False
    
    def _get_vars(self, vars_node):
        '''
        Return a dictionary of form {var_id: (var_name, var_node)}
        '''
        var_dict = {}
        var_name_nodes = utils.get_all_children_of_type(vars_node, 'field_identifier')
        for node in var_name_nodes:
            var_name = utils.text(self.code_bytes, node)
            var_id = self.class_id + "_" + var_name
            var_dict[var_id] = (var_name, node)

        return var_dict

    def _add_class_vars(self):
        for node in self.member_list_node.children:
            if self._is_var(node):
                self.representation['vars'] = {**self.representation['vars'],
                                               **self._get_vars(node)}
    

    ## Methods related to parsing methods.
    
    def _parse_class_members(self):
        """
        Parses the class member variables and methods, and updates the representation.
        """
        # Get the field_declaration_list node
        member_list_node = utils.get_first_child_of_type(self.root, 'field_declaration_list')
        if not member_list_node:
            return

        # Get all field_declaration nodes (members)
        member_nodes = utils.get_all_children_of_type(member_list_node, 'field_declaration')
        for node in member_nodes:
            # Extract member name and id
            name_node = utils.get_first_child_of_type(node, 'field_identifier')
            if name_node:
                member_name = utils.text(self.code_bytes, name_node)
                member_id = utils.get_node_id(name_node)
                self.representation['members'][member_id] = member_name

        # Get all method_declaration nodes (methods)
        method_nodes = utils.get_all_children_of_type(member_list_node, 'method_declaration')
        for node in method_nodes:
            method_name_node = utils.get_first_child_of_type(node, 'field_identifier')
            if method_name_node:
                method_name = utils.text(self.code_bytes, method_name_node)
                self.representation['methods'].append(method_name)


    def get_method(self, node):
        '''
        Return a tuple (method_id, method_name, method_node)
        '''
