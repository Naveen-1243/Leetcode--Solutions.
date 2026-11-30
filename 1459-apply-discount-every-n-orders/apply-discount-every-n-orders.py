class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.count=0
        self.discount=discount
        self.products={}
        for prod,pri in zip(products,prices):
            self.products[prod]=pri
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        total = 0
        for prod,am in zip(product,amount):
            total += am * self.products[prod]
        
        if self.count%self.n==0:
            total = total * ((100-self.discount)/100)
        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)