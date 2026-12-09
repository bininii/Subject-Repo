# 09/28 상속, 다형성
"""
다형성,
- 오버라이딩, (고객 등급별 계산이 상이함.)
- silver, gold
def calculate_grade(custom_grade):
if custom_grade == 'silver':
    discount = 0
    bouns = 0.05
elif custom_grade == 'gold':
    discount = 0.1
    bouns = 0.3
==> 추가적인 등급 발생 시 메서드를 변경해야함.
--> 기본 customer class 상속 받아서
계산하는 메서드만 수정해서 사용

"""
class Customer:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.bonus_points = 0
        self.grade = 'SILVER'
        self.bonus_ratio = 0.05  


    def calc_price(self, price):
        self.bonus_points += int(price * self.bonus_ratio)
        return price, self.bonus_points

class GoldCustomer(Customer):
    def __init__(self, id, name):
        super().__init__(id, name)
        self.grade = 'GOLD'
        self.bonus_ratio = 0.1
        self.discount_ratio = 0.05

    def calc_price(self, price):
        self.bonus_points += int(price * self.bonus_ratio)
        price = price - int(price * self.discount_ratio)
        return price, self.bonus_points

## class --> vip, agent-Id
class VIPCustomer(Customer):
    def __init__(self, id, name, agent_id):
        super().__init__(id, name)
        self.grade = 'VIP'
        self.bonus_ratio = 0.05
        self.discount_ratio = 0.1
        self.agent_id = agent_id  # 담당자 아이디 추가

    def calc_price(self, price):
        self.bonus_points += int(price * self.bonus_ratio)
        price = price - int(price * self.discount_ratio)
        return price, self.bonus_points


## main 문 작성해서 확인 해볼 것
if __name__ == '__main__':
    customer_silver = Customer(id=100, name='kim')  # 콜론(:)을 등호(=)로 변경했어요
    customer_gold = GoldCustomer(id=200, name='lee')
    customer_vip = VIPCustomer(id=300, name='park', agent_id=777)

    # 확인을 위한 출력문 추가
    print(f"실버 등급 결과: {customer_silver.calc_price(10000)}")
    print(f"골드 등급 결과: {customer_gold.calc_price(10000)}")
    print(f"VIP 등급 결과 (담당자: {customer_vip.agent_id}): {customer_vip.calc_price(10000)}")