class Complex:
    def __init__(self, re, im):
        self.re, self.im = re, im

    def __add__(self, o):
        return Complex(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return Complex(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __str__(self):
        return f"{self.re} {'+' if self.im >= 0 else '-'} {abs(self.im)}i"

a, b = Complex(3, 2), Complex(1, -4)
print(a + b, a * b, complex(3, 2) * complex(1, -4))
