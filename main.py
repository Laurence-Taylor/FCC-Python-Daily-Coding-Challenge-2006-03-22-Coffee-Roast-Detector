def detect_roast(beans):
    len_beans = len(beans)
    total = 0
    for i in range(len_beans):
        if beans[i] == "'":total += 1
        elif beans[i] == "-":total += 2 
        elif beans[i] == ".":total += 3 
    average = total/len_beans
    if average < 1.75: return "Light"
    elif 1.75 <= average <= 2.5: return "Medium"
    else: return "Dark"
    return beans

if __name__ == '__main__':
    print(detect_roast("''-''''''-'-''--''''"))
    print('----')
    print(detect_roast(".'-''-''..'''.-.-''-"))
    print('----')
    print(detect_roast("--.''--'-''.--..-.--"))
    print('----')
    print(detect_roast("-...'-......-..-...-"))
    print('----')
    print(detect_roast(".--.-..-......----.'"))
    print('----')
    print(detect_roast("..-..-..-..-....-.-."))
    print('----')
    print(detect_roast("-'-''''''..-'.''-'.'"))