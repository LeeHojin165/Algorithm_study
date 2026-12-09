# 계란으로 계란치기

# 계란에는 내구도와 무게가 정해져 있음
# 계란으로 계란을 치면 각 계란의 내구도는 상대 계란의 무게만큼 깎인다.

# 그리고 내구도가 0 이하가 되면 계란은 깨진다.

# 유현이가 인범이에게 알려준 퍼즐은 일렬로 놓여있는 계란에 대해 왼쪽부터
# 차례로 들어서 한 번씩만 다른 계란을 쳐 최대한 많은 계란을 깨는 문제

# 1. 가장 왼쪽 계란을 들고
# 2. 손에 들고 있는 계란으로 깨지지 않은 다른 계란 중에서 "하나"를 친다.
#    단 손에 든 계란이 깨졌거나 깨지지 않은 다른 계란이 없으면 치지 않고 넘어간다.
#   이후 손에 든 계란을 원래 자리에 내려놓고 3번으로
# 3. 가장 최근에 든 계란의 한 칸 오른쪽 계란을 손에 들고 2번 다시
#   가장 오른쪽이면 종료

# 최대한 많은 계란을 깨는 것이 목표


# 예상 풀이 : 백트래킹 아니면 완탐? N이 8밖에 안돼서 완탐도 되네
n = int(input())

egg = [[0]*2 for _ in range(n)]

for i in range(n):
    s, w = map(int, input().split())
    egg[i][0] = s
    egg[i][1] = w


result = -1
# 완탐
def egg_break(hand,egg,n):
    global result


    #맨 오른쪽이면 종료
    if hand == n:
        #egg 배열에서 내구도가 0 이하인 계란 개수세기
        cnt = 0
        for i in range(n):
            if egg[i][0] <= 0:
                cnt += 1
        result = max(result,cnt)

        return

    # 내구도
    hand_s = egg[hand][0]
    # 무게
    hand_w = egg[hand][1]

    # 내구도가 0이하 즉 깨져 있으면 넘어감
    if hand_s <= 0:
        egg_break(hand+1,egg,n)
        return

    #나를 제외한 모든 계란이 깨져있어도 넘어감
    isAllbreak = True
    for vic in range(n):
        if vic != hand and egg[vic][0] > 0:
            isAllbreak = False

    if isAllbreak:
        egg_break(hand + 1, egg, n)
        return
    # 안 깨져 있으면
    # 다른 계란 중에 안깨져 있는 계란 하나를 골라서 때린다. 여기서도 꺠진계란은 떄리지 않는다.
    # 여기서 백트래킹으로 간다. O(2^n) 이지만 n이 최대 8이라서 완탐해도 256밖에 안됨


    for vic in range(n):
        if vic == hand:
            continue

        victim_s = egg[vic][0]
        victim_w = egg[vic][1]

        if victim_s <= 0:
            continue

        # 무게 변화는 없고 내구도만 계산

        egg[hand][0] -= victim_w
        egg[hand][1] = hand_w

        egg[vic][0] -= hand_w
        egg[vic][1] = victim_w


        egg_break(hand+1,egg,n)
        #백트래킹 원상복구
        egg[hand][0] += victim_w
        egg[hand][1] = hand_w

        egg[vic][0] += hand_w
        egg[vic][1] = victim_w



egg_break(0,egg,n)
print(result)