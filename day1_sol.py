def top_3_common_mul(arr):
    l = {}
    for i in arr:
        if i not in l:
            l[i] = 1
        else:
            l[i] += 1

    sorted_l = dict(sorted(l.items(), key=lambda x: x[1], reverse=True))
    first_3_keys = list(sorted_l.keys())[:3]
    last_3_keys = list(sorted_l.keys())[-3:]


    res = 1
    for i in first_3_keys:
        res *= i

    res_2 = 1
    for i in last_3_keys:
        res_2 *= i
    
    return res, res_2

def main():
    with open("day1_input.txt", "r") as file:
        arr = [int(line.strip()) for line in file if line.strip()]

    ans, ans2 = top_3_common_mul(arr)
    print(ans, ans2)
    return 



if __name__ == "__main__":
    main()