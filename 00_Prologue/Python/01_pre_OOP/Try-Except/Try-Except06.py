# 조건
# 1. 나이를 입력받아 int로 변환한다.
# 2. 나이가 0 이하라면 Exception을 발생시킨다.
# 3. 나이가 120을 초과하면 Exception을 발생시킨다.
# 4. 숫자가 아닌 값을 입력하면 ValueError를 처리한다.
# 5. except에서 예외 객체 e를 전달받는다.
# 6. 예외가 발생하지 않으면 else에서 가입 가능 메시지를 출력한다.
# 7. finally에서는 항상 "나이 확인을 종료합니다."를 출력한다.

age = input("나이 입력> ")
try:
    age = int(age)

    if age <= 0 or age > 120:
        raise Exception("정확한 나이를 입력하세요.")
    
except ValueError:
    print("숫자를 입력하세요.")
except Exception as e:
    print(e)
else:
    print(f"나이: {age}")
finally:
    print("나이 확인을 종료합니다.")