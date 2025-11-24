def hanoi(n, source, auxiliary,  target,steps= 0):
    steps += 1
    if n == 1:
        print("Move disk 1 from {} to {} ".format(source, target))
        print(steps)
        return steps
    else:
        hanoi(n - 1, source,  target, auxiliary)
        print("Move disk {} from {} to {} ".format(n, source, target))
        hanoi(n - 1, target,  source, auxiliary)



print(hanoi(3, 'A', 'B', 'C'))  # A, B and C are names of rods