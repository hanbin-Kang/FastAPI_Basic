# 조건
# 1. 사용자에게 점수를 입력받는다.
# 2. 입력값을 정수(int)로 변환한다.
# 3. 점수가 0점 미만이거나 100점을 초과하면 Exception을 발생시킨다.
# 4. 숫자가 아닌 값을 입력하면 ValueError를 처리한다.
# 5. 예외가 발생하지 않으면 점수를 출력한다.

score = input("점수 입력> ")
try:
    score = int(score)

    if score < 0 or score > 100:
        raise(Exception)
    
except ValueError:
    print("숫자만 입력하세요.")
except Exception:
    print("알맞은 점수를 입력하세요.")
else:
    print(f"점수: {score}점")

# 'except Exception as e:'로 작성하면 발생한 예외 객체를 e 변수로 참조할 수 있다.