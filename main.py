class Student:
    def __init__(self, ism, yosh, baholar):
        self.ism = ism
        self.yosh = yosh
        self.baholar = baholar

    def ortacha_baho(self):
        if len(self.baholar) == 0:
            return 0
        return sum(self.baholar) / len(self.baholar)
```

```python
# Misol:
student = Student("Ali", 20, [90, 80, 70])
print(student.ism)  # Ali
print(student.yosh)  # 20
print(student.baholar)  # [90, 80, 70]
print(student.ortacha_baho())  # 80.0
