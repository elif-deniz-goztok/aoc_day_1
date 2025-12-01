import sys
def solve_puzzle(input_f):
    answer = 0
    position = 50
    actions_list = input_f.read().split('\n')

    for action in actions_list:
        way_to_go = action[0:1]
        mod_res = divmod(int(action[1:]), 100)

        if way_to_go == "L" :
            position = position - mod_res[1]
            if position < 0:
                position = position + 100

        if way_to_go == "R" :
            position = position + mod_res[1]
            if position > 99:
                position = position - 100

        if position == 0 :
            answer += 1

        print(position)

    print("answer: " + str(answer))

if __name__ == '__main__':
    input_file = open(sys.argv[1], "r")
    solve_puzzle(input_file)
