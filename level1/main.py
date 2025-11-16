
# You are given a list of movement sequences of a spaceship
# ▪ A movement sequence is a list of paces
# ▪ A pace is represented by an integer
# − "5" takes 5 units of time and moves 1 unit of space
# − "4" takes 4 units of time and moves 1 unit of space
# ▪ For each sequence, calculate the time it takes to complete
# ▪ All integers will be greater than 0

if __name__ == '__main__':
    try:
        result = 0
        with open("level1_2_large.in", ) as file:
            for i, line in enumerate(file):
                if i == 0:
                    continue
                for word in line:
                    if word == ' ':
                        continue
                    if word == '\n':
                        break
                    num = int(word)
                    result += num
                print(result)
    
                res = str(result)
                print(res)
                with open("result_large.txt", 'a') as f:
                    f.write(f"{res}\n")
                result = 0

    except ValueError as e:
        print(f"Failed at: {e}")