class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.i = 0
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.i += 1
        bill = sum(self.price_map[prod] * count for prod, count in zip(product, amount))

        if self.i % self.n == 0:
            return bill * ((100 - self.discount) / 100)
        return bill



# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)