class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.products=products
        self.prices=prices
        self.count=0
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count+=1
        k=len(product)
        bill=0.0
        for i in range(k):
            z=self.products.index(product[i])
            bill+=amount[i]*(self.prices[z])
        
        if(self.count%self.n==0):
            bill=(bill*((100-self.discount)/100))
        
        return bill
        



        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)