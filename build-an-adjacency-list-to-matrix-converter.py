** start of main.py **

def adjacency_list_to_matrix(adj_list):
    #start by figuring out the width of the matrix
    node_no = len(adj_list)
    print(f"Number of nodes: {node_no}")

    matrix = [[0 for _ in range(node_no)] for _ in range(node_no)]

    #print(matrix)

    #iterate thru rows of matrix
    for row in range(node_no):
        print(f"Row {row}")
        for column in range(node_no):
            #print(column)
            if column in adj_list[row]:
                matrix[row][column] = 1
                #print(adj_list[row][column])
            #print(adj_list.get(row))

    for row in range(node_no):
        print(matrix[row])
    return matrix


adjacency_list_to_matrix({0: [1, 2], 1: [2], 2: [0, 3], 3: [2]})

** end of main.py **

