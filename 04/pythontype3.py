a, b = 1, 2          # 다중 대입 (JS: const [a, b] = [1, 2])
a, b = b, a          # 스왑. 임시 변수 필요 없음
x = y = 0            # 같은 값으로 초기화
count = 0
count += 1           # ++ 는 없다
MAX_RETRY = 3        # 상수: 문법이 아니라 '관례'. 재대입 막아주지 않음
port = 8080
port = "8080"        # 동적 타입: 같은 변수에 다른 타입도 OK (권장은 X)
print(a, b, count)
port_num = 8080
print(1 <= port_num <= 65535)   # 비교 연쇄