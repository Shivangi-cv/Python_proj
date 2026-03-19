class BaseChai:
    def __init__(self, type_):
        self.type = type_
    
    def prepare(self):
        print(f"Preparing {self.type} chai...")

#Inheritance
class MasalaChai(BaseChai):

    def add_spices(self):
        print("Adding ginger")

#composition when inherit the properties without taking instance in class call
class ChaiShop:
    chai_cls = BaseChai

    def __init__(self):
        self.chai = self.chai_cls("Regular")

    def serve(self):
        print(f"Serving {self.chai.type} chai in the shop")
        self.chai.prepare()

class FancyChaiShop(ChaiShop):#inheritance
    chai_cls = MasalaChai #composition

shop = ChaiShop()
fancy = FancyChaiShop()
shop.serve()
fancy.serve()
#fancy.chai_cls.add_spices() it will give error for missing argument
fancy.chai.add_spices()#context issue resolved somehwere constructor is called
