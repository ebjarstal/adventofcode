
if __name__ == "__main__":
    with open("ids.txt", "r") as f:
        ids = f.read().split("\n")
        ids = [int(id) for id in ids if len(id) > 0]
        d = {}
        for id in ids:
            d[id] = d.get(id, 0) + 1
        res1, res2 = 1, 1
        for id in set(ids):
            if d[id] in sorted(d.values(), reverse=True)[:3]:
                res1 *= id
            if d[id] in sorted(d.values())[:3]:
                res2 *= id
        print(f"part 1: {res1}, part 2: {res2}")