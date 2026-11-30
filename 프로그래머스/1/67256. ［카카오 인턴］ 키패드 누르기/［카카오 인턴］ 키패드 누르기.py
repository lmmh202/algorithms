def solution(numbers, hand):
    answer = ''
    
    pos = {
        1: (0, 0), 2: (1, 0), 3: (2, 0),
        4: (0, 1), 5: (1, 1), 6: (2, 1),
        7: (0, 2), 8: (1, 2), 9: (2, 2),
        '*': (0, 3), 0: (1, 3), '#': (2, 3)
    }
    
    leftpos = pos['*']
    rightpos = pos['#']
    
    for num in numbers:
        if num in [1,4,7]:
            answer += 'L'
            leftpos = pos[num]
        elif num in [3,6,9]:
            answer += 'R'
            rightpos = pos[num]
        else:
            dl = dist(leftpos, pos[num])
            dr = dist(rightpos, pos[num])

            if dl < dr:
                answer += 'L'
                leftpos = pos[num]
            elif dl > dr:
                answer += 'R'
                rightpos = pos[num]
            else:
                if hand == 'right':
                    answer += 'R'
                    rightpos = pos[num]
                elif hand == 'left':
                    answer += 'L'
                    leftpos = pos[num]
    return answer

def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])