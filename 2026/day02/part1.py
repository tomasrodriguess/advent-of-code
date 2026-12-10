length=6
data = {
    'r':0,
    'o':1,
    'y':2,
    'g':3,
    'b':4,
    'v':5
}
pos = 0
distance=0


def find_distance_to_next_letter(pos,letter):
    if data[letter] == pos:
        return 6
    distance_relative = data[letter]-pos
    if distance_relative<0:
        return length-pos+data[letter]
    else:
        return distance_relative


with open("2026\\day02\\resources\\input.txt", encoding='utf-8') as file:
    for letter in file.read():
        distance+=find_distance_to_next_letter(pos,letter)
        pos = data[letter]


print(distance)

