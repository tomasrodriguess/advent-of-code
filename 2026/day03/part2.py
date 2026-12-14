from operator import pos


# with open("resources\\input.txt", encoding='utf-8') as file:
with open("2026\\day03\\resources\\input.txt", encoding='utf-8') as file:
    grid = [list(line.strip()) for line in file.readlines()]

    def check_if_is_square(i,j,size):
        if i+size >= len(grid) or j+size >= len(grid[i]):
            return False
        if grid[i][j] == "#" and grid[i][j+size] == "#" and grid[i+size][j] == "#" and grid[i+size][j+size] == "#":
            return True
        return False

    def check_rotated_square(i,j,x,y):
        #point1 = (i,j)
        #point2 = (x,y)
        
        x_distance = x - j
        y_distance = y - i

        if x>=j or y<=i:
            return False
        
        point3 =(x+y_distance,y-x_distance)
        if point3[0] < 0 or point3[1] < 0 or point3[1] >= len(grid) or point3[0] >= len(grid[point3[1]]):
            return False
        if grid[point3[1]][point3[0]] != "#":
            return False

        point4 =(point3[0]-x_distance,point3[1]-y_distance)
        if point4[0] < 0 or point4[1] < 0 or point4[1] >= len(grid) or point4[0] >= len(grid[point4[1]]):
            return False
        if grid[point4[1]][point4[0]] != "#":
            return False
        return True
        
        # if 0 <= point1[0] < len(grid) and 0 <= point1[1] < len(grid[point1[0]]) and 0 <= point2[0] < len(grid) and 0 <= point2[1] < len(grid[point2[0]]):
        #     if grid[point1[1]][point1[0]] == "#" and grid[point2[1]][point2[0]] == "#":
        #         if point1[0]>i or point1[1]<j or point2[0]>x or point2[1]<y:
        #             return False
        #         return True
        return False
    
#i para a direita
#j para baixo
# y para baixo
#x para a direita

    def count_rotated_squares(i,j):
        count = 0
        for y in range(i+1, len(grid)):
            for x in range(0, len(grid[y])):
                if grid[y][x] == "#":
                    if check_rotated_square(i,j,x,y):
                        count += 1
        return count


    def check_for_squares(i,j):
        count = 0
        for x in range(i+1, len(grid)):
            if check_if_is_square(i,j,x-i):
                count += 1
        return count + count_rotated_squares(i,j)

    squares = 0
    for i in range(0, len(grid)):
        for j in range(0, len(grid[i])):
            if grid[i][j] == "#":
                squares += check_for_squares(i,j)

    print(squares)







