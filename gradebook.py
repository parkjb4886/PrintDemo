# -*- coding: utf-8 -*-
# 평균 계산 프로그램

# 평균 점수를 계산하는 함수
def mean(scores):
    # 점수가 없는 경우는 0으로 처리
    if not scores:
        return 0
    return sum(scores) / len(scores)

# 평균 점수에 따라 학점을 정하는 함수
def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# 한 명의 학생 정보를 저장하는 클래스
class Student:
    # 이름과 점수를 저장
    def __init__(self, name, scores):
        self.name = name          # 학생 이름
        self.scores = scores      # 학생의 점수 리스트

    # 평균 계산
    def average(self):
        return mean(self.scores)

    # 학점 계산
    def grade(self):
        return letter_grade(self.average())

# 여러 학생을 관리하는 클래스
class GradeBook:
    def __init__(self):
        self.students = []  # 학생들을 저장할 리스트

    # 학생 추가
    def add_student(self, student):
        self.students.append(student)

    # 전체 반 평균 계산
    def class_average(self):
        total = 0
        if not self.students:
             return 0
        for s in self.students:
            total += s.average()
        return total / len(self.students)

# 프로그램의 시작 부분 (메인 함수)
def main():
    # 학생 객체 생성
    alice = Student("Alice", [90, 85, 92])
    bob = Student("Bob", [70, 75, 68])

    # 학적부 생성 후 학생 추가
    gb = GradeBook()
    gb.add_student(alice)
    gb.add_student(bob)

    # 전체 반 평균 출력
    print(f"전체 반 평균 점수: {round(gb.class_average(), 2)}")
    print("-" * 30)

    # 각 학생의 평균과 학점 출력
    for s in gb.students:
        # 이미지에 있는 출력 형식을 반영했습니다.
        print(f"이름: {s.name:<5} | 평균: {s.average():.1f} | 학점: {s.grade()}")

# 프로그램 시작
if __name__ == "__main__":
    main()