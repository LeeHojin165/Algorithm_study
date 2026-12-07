from collections import deque
# 보드 개수
n = int(input())
#그냥 보드는 0
matrix = [[0] * (n+1) for _ in range(n+1)]

#뱀은 2 1,1에는 사과가 없음
matrix[1][1] = 2
# 사과개수
k = int(input())

# 사과위치
apple_list = []
for _ in range(k):
    r, c = map(int, input().split())
    #사과는 1
    matrix[r][c] = 1
    apple_list.append((r, c))

# 방향 변환 횟수
l = int(input())

SecondRot = [0] * 10000
for _ in range(l):
    # x초 후 C방향으로 90도 회전시킨다. x는 10000 이하의 양의 정수
    # 방향 전환 정보는 x가 증가하는 순으로
    x, c = map(str,input().split())
    x = int(x)
    SecondRot[x] = c

#상우하좌
dr =[-1,0,1,0]
dc =[0,1,0,-1]


#현재 시간
cur_time = 0
#현재 머리 위치
head_r, head_c = 1,1

#현 꼬리 위치
tail_r, tail_c = 1,1

#현재 방향
cur_dir = 1

#뱀의 몸 정보 큐
queue = deque([(1,1)])
# 자기 몸에 박거나 벽에 박을 때까지 시뮬레이션
while True:


    if SecondRot[cur_time] == 'L':
        # 왼쪽으로 90도
        cur_dir = (cur_dir - 1) % 4
    elif SecondRot[cur_time] == 'D':
        # 오른쪽으로 90도
        cur_dir = (cur_dir + 1) % 4

    # 1초가 지나고
    cur_time += 1

    head_r, head_c = head_r + dr[cur_dir], head_c + dc[cur_dir]
    #다음칸 까지 머리를 늘림 벽이나 자기자신의 몸과 부딪히지 않으면
    if 1<= head_r < n+1 and 1 <= head_c < n+1 and matrix[head_r][head_c] != 2:
        queue.append((head_r, head_c))
        #만약 머리가 사과가 아니면 꼬리부분을 다시 0으로
        if matrix[head_r][head_c] != 1:
            matrix[tail_r][tail_c] = 0
            #큐에 가장 먼저 들어갔던 애가 꼬리임 걔를 빼고 맨앞에 있는애로 꼬리 위치를 갱신
            queue.popleft()
            tail_r, tail_c= queue[0]
        #만약에 사과를 먹는다면 꼬리는 가만히 있음
        matrix[head_r][head_c] = 2

    else:
        break

# for row in matrix:
#     print(row)
print(cur_time)