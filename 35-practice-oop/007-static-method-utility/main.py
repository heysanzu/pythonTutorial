class MathTools:
    @staticmethod
    def is_even(n):
        return n % 2 == 0

    @staticmethod
    def clamp(x, low, high):
        return max(low, min(x, high))

print(MathTools.is_even(10), MathTools.clamp(15, 0, 10), MathTools.clamp(-3, 0, 10))
