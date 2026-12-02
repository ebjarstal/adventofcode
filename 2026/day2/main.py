
def dist(w1: str, w2: str) -> int:
    if w2i[w1] < w2i[w2]:
        return w2i[w2] - w2i[w1]
    return 6 - (w2i[w1] - w2i[w2])

if __name__ == "__main__":
    with open("waypoints.txt", "r") as f:
        p = f.read()

        # part 1
        w2i = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
        res1, cur = 0, 'r'
        for w in p:
            res1 += dist(cur, w)
            cur = w

        # part 2
        res2, cur = 0, 'r'
        d = {}
        for w in p:
            d[w] = d.get(w, 0) + 1
        l = []
        for w in ['r', 'o', 'y', 'g', 'b', 'v']:
            l.append(w * d.get(w, 0))
        s = l[0] + l[5] + l[3] + l[2] + l[1]
        for w in s:
            res2 += dist(cur, w)
            cur = w

        print(res1, res2)