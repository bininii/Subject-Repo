from multipledispatch import dispatch

class SampleCalc:
    @dispatch(int, int)
    def add(self, a, b):
        return a + b

    @dispatch(int, int, int)
    def add(self, a, b, c):
        return a + b + c

## Student class에서 오버로딩을 사용해서
## 객체 생성 시 다르게 만들어지는 것을 확인해보세요.
class Student:
    @dispatch()
    def __init__(self):
        self.id = 0
        self.name = ""
        self.grade = 0

    #id, name 받을 때(int, str)
    @dispatch(int, str)
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.grade = 0

    # id, name, grade 다 받을때(int, str, int)
    # ex. 학생3 = Student(학번, 이름, 학년)
    @dispatch(int, str, int)
    def __init__(self, id, name, grade):
        self.id = id
        self.name = name
        self.grade = grade

if __name__ == '__main__':
    std1 = Student()
    std2 = Student(20001000, 'kim')
    std3 = Student(20001001, 'Lee', 2)

# 필요한 패키지 등 설치 및 테스트 해볼 것
