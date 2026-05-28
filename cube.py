from math import sin, cos
from time import sleep

# 화면 크기
width = 100
height = 30

# 카메라가 큐브로부터 떨어져있는 거리
CamDistance = 120

# 카메라가 화면으로부터 떨어져있는 거리
Zp = 60

# 큐브 크기 (부피 아님)
cubeWidth = 10

# 각도
A = 0
B = 0
C = 0

# 버퍼 선언
buffer = []
zBuffer = []

# A_cs = [cos(A), sin(A)] (A_cos sin)
A_cs = [0.0, 0.0]
B_cs = [0.0, 0.0]
C_cs = [0.0, 0.0]

# 미리 계산할 공식 선언
form1 = 0.0
form2 = 0.0
form3 = 0.0
form4 = 0.0
form5 = 0.0
form6 = 0.0
form7 = 0.0
form8 = 0.0


# 3D 회전행렬 적용후 X,Y,Z 좌표 반환하는 함수
def cacX(i, j, k):
    return i * form1 + j * form2 + k * form3


def cacY(i, j, k):
    return i * form4 + j * form5 + k * form6


def cacZ(i, j, k):
    return -i * B_cs[1] + j * form7 + k * form8


# 특정 점을 투영해서 버퍼에 저장하는 함수
def projection(i, j, k, chr):
    # 가상의 x,y,z 계산
    x = cacX(i, j, k)
    y = cacY(i, j, k)
    z = cacZ(i, j, k) + CamDistance

    # 2D 좌표에 투영
    ooz = 1 / z
    nx = int(width / 2 + ooz * x * Zp * 2)
    ny = int(height / 2 + ooz * y * Zp)

    # z 값 비교 후, 앞에 있다면 업데이트 후 버퍼에 추가
    idx = nx + ny * width
    if idx > 0 and idx < width * height and zBuffer[idx] < ooz:
        buffer[idx] = chr
        zBuffer[idx] = ooz


# 버퍼 초기화 (메모리 할당용)
for i in range(width * height):
    buffer.append(" ")
    zBuffer.append(0)

# 메인 루프
while True:
    # 커서 숨기기 및 맨 앞으로 보내기
    print("\033[?25l\033[H", end="")

    # 삼각함수 미리 계산
    A_cs[0] = cos(A)
    A_cs[1] = sin(A)
    B_cs[0] = cos(B)
    B_cs[1] = sin(B)
    C_cs[0] = cos(C)
    C_cs[1] = sin(C)

    # 공식들 미리 계산
    form1 = A_cs[0] * B_cs[0]
    form2 = A_cs[0] * B_cs[1] * C_cs[1] - A_cs[1] * C_cs[0]
    form3 = A_cs[0] * B_cs[1] * C_cs[0] + A_cs[1] * C_cs[1]

    form4 = A_cs[1] * B_cs[0]
    form5 = A_cs[1] * B_cs[1] * C_cs[1] + A_cs[0] * C_cs[0]
    form6 = A_cs[1] * B_cs[1] * C_cs[0] - A_cs[0] * C_cs[1]

    form7 = B_cs[0] * C_cs[1]
    form8 = B_cs[0] * C_cs[0]

    # 버퍼 초기화
    for i, v in enumerate(buffer):
        buffer[i] = " "
    for i, v in enumerate(zBuffer):
        zBuffer[i] = 0

    # 큐브 그리기
    for h in range(-cubeWidth * 10, cubeWidth * 10, 5):
        for w in range(-cubeWidth * 10, cubeWidth * 10, 5):
            projection(h / 10, w / 10, cubeWidth, "#")
            projection(w / 10, cubeWidth, h / 10, "$")
            projection(cubeWidth, h / 10, w / 10, "%")
            projection(h / 10, w / 10, -cubeWidth, "~")
            projection(w / 10, -cubeWidth, h / 10, "+")
            projection(-cubeWidth, h / 10, w / 10, ";")

    # 버퍼 출력
    for y in range(height):
        for x in range(width):
            print(buffer[x + y * width], end="")
        print("")

    # 각도 수정
    A = A + 0.05
    B = B + 0.05
    C = C + 0.01

    # 0.01초 대기
    sleep(0.01)
