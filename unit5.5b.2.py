# Multilevel
class A:
    def feature_a(self):
        print("Feature A")

class B(A):
    def feature_b(self):
        print("Feature B")

class C(B):
    def feature_c(self):
        print("Feature C")

# Multiple
class Father:
    def skill_f(self):
        print("Father skill")

class Mother:
    def skill_m(self):
        print("Mother skill")

class Child(Father, Mother):
    pass

obj = C()
obj.feature_a(); obj.feature_b(); obj.feature_c()
ch = Child()
ch.skill_f(); ch.skill_m()