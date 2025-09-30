def add_number(num1, num2):
    sum_num = num1 + num2
    print(f'{num1}과 {num2}를 합하여 {sum_num}를 얻었습니다. 이 값을 return합니다.')
    return sum_num


def main():
    age = 19
    weight = 70.5
    score = "100"
    name = "홍길동" # '홍길동'도 가능
    graduated = True

    # 다양한 출력
    print("score 출력 :", score)
    print("score 출력 : "+score)
    print(f"score 출력 : {score}")
    print("age 출력 : "+str(age))
    print("="*100)

    # 데이터 타입과 리스트
    member = [age, weight, score, name, graduated]
    print(type(age), type(weight), type(score), type(name), type(graduated), type(member), type(member[0]))
    print(member)
    print("="*100)

    # 리스트 출력, 
    print(member[0], member[1], member[2], member[3], member[4])
    print(f"age는 {member[0]}, weight는 {member[1]}, score는 {member[2]}, name은 {member[3]}, graduated는 {member[4]}")
    print("="*100)

    # 리스트 연산
    scores = [10, 20, 30, 40, 50]
    print(scores * 2)
    # numpy 연산
    import numpy as np
    print(np.array(scores)*2)
    print("="*100)

    # 숫자 연산
    print(age + weight)
    # 문자 연산
    print(score + name)
    print("="*100)

    # 조건문
    if age >= 65:
        print("노인")
    elif age >= 34:
        print("중장년")
    elif age >= 19:
        print("청년") 
    else:
        print("미성년")
    print("="*100)

    # 반복문
    score_sum = 0
    for score in scores:
        if score >= 30:
            score_sum = score_sum + score
        else:
            print(f'score가 {score}이어서, 30보다 작습니다.')
            continue
            print(f'continue 다음의 문장도 실행하는지 확인해보겠습니다.')

        print(f'{score}를 score_sum에 더합니다.')

    print(f'score_sum은 {score_sum}입니다.')
    print("="*100)

    # 반복문2
    score_sum = 0
    for i, score in enumerate(scores):
        if score >= 30:
            score_sum = score_sum + score
        else:
            print(f'{i}. score가 {score}이어서, 30보다 작습니다.')
            continue
            print(f'continue 다음의 문장도 실행하는지 확인해보겠습니다.')
            
        print(f'{i}. {score}를 score_sum에 더합니다.')

    print(f'score_sum은 {score_sum}입니다.')
    print("="*100)


    # 반복문3
    ages = [11, 22, 33, 44, 55]
    score_sum = 0
    age_sum = 0
    for score, age in zip(scores, ages):
        if score >= 30:
            score_sum = score_sum + score
            age_sum = age_sum + age
        else:
            print(f'{i}. score가 {score}이어서, 30보다 작습니다.')
            continue
            print(f'continue 다음의 문장도 실행하는지 확인해보겠습니다.')
            
        print(f'{i}. {score}를 score_sum에 더합니다. {age}도 age_sum에 더합니다.')

    print(f'score_sum은 {score_sum}입니다. age_sum은 {age_sum}입니다.')
    print("="*100)


    # 예외처리
    # print(age + score)
    print(age + int(score))
    try:
        print(age + score)
    except:
        print('오류가 발생했습니다.')
    finally:
        print('이용해 주셔서 감사합니다.')

    # 함수 실행
    num1 = age
    num2 = weight
    sum_num = add_number(num1, num2)
    print(f'{sum_num}을 결과로 받았습니다.')

    sum_num = add_number(age, weight)
    print(f'{sum_num}을 결과로 받았습니다.')


if __name__ == "__main__":
    main()