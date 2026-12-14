from operator import pos


with open("resources\\input.txt", encoding='utf-8') as file:
# with open("2026\\day03\\resources\\input.txt", encoding='utf-8') as file:
    grid = [list(line.strip()) for line in file.readlines()]

    def check_if_is_square(i,j,size):
        if i+size >= len(grid) or j+size >= len(grid[i]):
            return False
        if grid[i][j] == "#" and grid[i][j+size] == "#" and grid[i+size][j] == "#" and grid[i+size][j+size] == "#":
            return True
        return False

    def check_for_squares(i,j):
        count = 0
        for x in range(i+1, len(grid)):
           if check_if_is_square(i,j,x-i): 
                count += 1
        return count

    squares = 0
    for i in range(0, len(grid)):
        for j in range(0, len(grid[i])):
            squares += check_for_squares(i,j)

    print(squares)


            


    

