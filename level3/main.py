def one_seq(neg):
    if neg == True:
        seq = "0 -5 0"
    else:
        seq = "0 5 0"
    return seq

def two_seq(neg):
    if neg == True:
        seq = "0 -5 -5 0"
    else:
        seq = "0 5 5 0"
    return seq

def three_seq(neg):
    if neg == True:
        seq = "0 -5 -4 -5 0"
    else:
        seq = "0 5 4 5 0"
    return seq

def four_seq(neg):
    if neg == True:
        seq = "0 -5 -4 -4 -5 0"
    else:
        seq = "0 5 4 4 5 0"
    return seq

def five_seq(neg):
    if neg == True:
        seq = "0 -5 -4 -3 -4 -5 0"
    else:
        seq = "0 5 4 3 4 5 0"
    return seq

def six_seq(neg):
    if neg == True:
        seq = "0 -5 -4 -3 -3 -4 -5 0"
    else:
        seq = "0 5 4 3 3 4 5 0"
    return seq

def seven_seq(neg):
    if neg == True:
        seq = "0 -5 -4 -3 -2 -3 -4 -5 0"
    else:
        seq = "0 5 4 3 2 3 4 5 0"
    return seq

def eight_seq(neg):
    if neg == True:
        seq = "0 -5 -4 -3 -2 -2 -3 -4 -5 0"
    else:
        seq = "0 5 4 3 2 2 3 4 5 0"
    return seq

def nine_seq(neg):
    if neg == True:
        seq = "0 -5 -4 -3 -2 -1 -2 -3 -4 -5 0"
    else:
        seq = "0 5 4 3 2 1 2 3 4 5 0"
    return seq

if __name__ == '__main__':
    seq = ""
    pos = 0
    n_pos = 0
    l_time = 0
    neg = False

    try:
        with open("level3_2_large.in", ) as file:
            for i, line in enumerate(file):
                if i == 0:
                    continue

                values = line.split()
                for i, key in enumerate(values):
                    if i == 0:
                        pos = key
                    if i == 1:
                        l_time = key

                if pos[0] == '-':
                    neg = True
                    pos = pos[1:]
                
                pos = int(pos)
                n_pos = pos
                if pos == 1:
                    seq = one_seq(neg)

                if pos == 2:
                    seq = two_seq(neg)
                
                if pos == 3:
                    seq = three_seq(neg)

                if pos == 4:
                    seq = four_seq(neg)

                if pos == 5:
                    seq = five_seq(neg)

                if pos == 6:
                    seq = six_seq(neg)

                if pos == 7:
                    seq = seven_seq(neg)

                if pos == 8:
                    seq = eight_seq(neg)

                if pos == 9:
                    seq = nine_seq(neg)

                if pos >= 10:
                    if neg == True:
                        seq = "0 -5 -4 -3 -2 -1 "
                    else:
                        seq = "0 5 4 3 2 1 "
                    n_pos -= 10
                    for i in range(n_pos):
                        if neg == True:
                            seq += "-1 "
                        else:
                            seq += "1 "
                    if neg == True:
                        seq += "-1 -2 -3 -4 -5 0"
                    else:
                        seq += "1 2 3 4 5 0"
                    
                with open("result_large.txt", 'a') as f:
                    f.write(f"{seq}\n")
                l_time = 0
                pos = 0
                seq = ""
                n_pos = 0
    except ValueError as e:
        print(f"Failed at: {e}")
