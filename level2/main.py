
# You are given a list of movement sequences of a spaceship
# ▪ A movement sequence is a list of paces
# ▪ A pace is represented by an integer
# − "5" takes 5 units of time and moves 1 unit of space
# − "4" takes 4 units of time and moves 1 unit of space
# ▪ For each sequence, calculate the time it takes to complete
# ▪ All integers will be greater than 0

if __name__ == '__main__':
    try:
        pos = 0
        time = 0
        neg = False
        with open("level2_2_large.in", ) as file:
            for i, line in enumerate(file):
                if i == 0:
                    continue
                for word in line:
                    if word == ' ':
                        continue
                    if word == '\n':
                        break
                    if word == '0':
                        time += 1
                        continue
                    if word == '-':
                        neg = True
                        continue
                    t_num = int(word)
                    time += t_num
                    if neg:
                        pos -= 1
                        print(neg)
                    else:
                        pos += 1
                    neg = False
    
                s_time = str(time)
                s_pos = str(pos)
                with open("result_large.txt", 'a') as f:
                    f.write(f"{s_pos} {s_time}\n")
                time = 0
                pos = 0

    except ValueError as e:
        print(f"Failed at: {e}")