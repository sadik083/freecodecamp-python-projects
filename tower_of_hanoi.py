def hanoi_solver(n):
    rods = [list(range(n, 0, -1)), [], []]
    states = [f"{rods[0]} {rods[1]} {rods[2]}"]

    def move_disks(count, source, auxiliary, target):
        if count == 0:
            return
        move_disks(count - 1, source, target, auxiliary)
        rods[target].append(rods[source].pop())
        states.append(f"{rods[0]} {rods[1]} {rods[2]}")
        move_disks(count - 1, auxiliary, source, target)

    move_disks(n, 0, 1, 2)
    return "\n".join(states)

if __name__ == "__main__":
    print(hanoi_solver(3))