TREE = '#'

if __name__ == "__main__":
    with open("map.txt", "r") as f:
        print("opened", f.name)
        tree_map = f.read().split("\n")
        N = len(tree_map)

        # part 1
        count = 0
        for i in range(N):
            for j in range(N):
                if tree_map[i][j] != TREE:
                    continue
                for k in range(1, min(N-i, N-j)):
                    if tree_map[i][j+k] == TREE and tree_map[i+k][j] == TREE and tree_map[i+k][j+k] == TREE:
                        count += 1
        print("part 1:", count)

        # part 2
        count = 0

        def is_out_of_bounds(i, j) -> bool:
            return i < 0 or i > N-1 or j < 0 or j > N-1

        def is_floating(i, j) -> bool:
            return i-int(i) != 0 or j-int(j) != 0

        def is_tree(i, j) -> bool:
            return tree_map[int(i)][int(j)] == TREE

        for i1 in range(N):
            for j1 in range(N):
                if tree_map[i1][j1] != TREE:
                    continue
                a_i, a_j = i1, j1
                for i2 in range(i1+1, N):
                    for j2 in range(j1, N):
                        if tree_map[i2][j2] != TREE:
                            continue
                        c_i, c_j = i2, j2

                        o_i = (a_i+c_i)/2
                        o_j = (a_j+c_j)/2

                        di = c_i-o_i
                        dj = c_j-o_j

                        b_i = o_i-dj
                        b_j = o_j+di

                        d_i = o_i+dj
                        d_j = o_j-di

                        if is_out_of_bounds(b_i, b_j) or is_out_of_bounds(d_i, d_j):
                            continue

                        if is_floating(b_i, b_j) or is_floating(d_i, d_j):
                            continue

                        if not is_tree(b_i, b_j) or not is_tree(d_i, d_j):
                            continue

                        count += 1

        print("part 2:", count)