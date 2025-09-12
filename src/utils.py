import pathlib


def get_first_child_of_type(node, type):
    for child in node.children:
        if child.type == type:
            return child
    return None


def get_all_children_of_type(node, type):
    children = []
    for child in node.children:
        if child.type == type:
            children.append(child)
    return children


def file_to_bytes(path): 
    return pathlib.Path(path).read_bytes()


def text(code, node):
    '''
    @arg code : Code in bytes, rather thatn text.
    '''
    return code[node.start_byte:node.end_byte].decode("utf-8", errors="ignore")
    

def print_tree(node, code_bytes):
    '''
    Dfs throught the tree and print the node type children, the content if the 
    node is not a class/struct/funtion.
    For debugging purpose.
    '''

    big = {'class_specifier', 'struct_specifier', 'function_declarator', 'function_definition'}
    print(f"Node type: {node.type}")
    if not node.type in big:
        print("Content ====>")
        print(text(code_bytes, node)) 
        print("<====")
    print("------------")
    print("Children:")
    for child in node.children:
        print(f"    {child.type}")

    print("============================================================")
    print()
    print()
    
    for child in node.children:
        print_tree(child, code_bytes)