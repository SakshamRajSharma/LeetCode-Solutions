
from decimal import Decimal, localcontext

class Solution:
    def myPow(self, x: float, n: int) -> float:
        with localcontext() as ctx:
            ctx.prec = 80

            base = Decimal.from_float(x)
            result = base ** n

            return float(result)
