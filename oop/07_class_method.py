class ChaiOrder:

    def __init__(self, tea_type, sweetness, size):
        self.tea_type = tea_type
        self.sweetness = sweetness
        self.size = size
        
   #when we create call the constructor we accept all the values, direct, or in dict form or string form, list form

    @classmethod
    def from_dict(cls, order_data):
        return cls(
            order_data["tea_type"],
            order_data["sweetness"],
            order_data["size"]
        )
    #cls is class reference, we cannot write self in decorators
    #cls() is calling the class constructor

    @classmethod
    def from_string(cls, order_string):
        tea_type, sweetness, size = order_string.split("-")
        return cls(
            tea_type, sweetness, size
        )
    
order1 = ChaiOrder.from_dict({"tea_type":"masala",
                              "sweetness":"medium",
                              "size":"half"})

order2 = ChaiOrder.from_string("Ginger-Low-Small")

order3 = ChaiOrder("Larger", "Low", "Large")

print(order1)
print(order1.__dict__) #dunders
print(order2.__dict__)
print(order3.__dict__)

#understand the static method
class ChaiUtils:
    @staticmethod
    def is_valid_size(size):
        return size in ["Small", "Medium", "Large"]
    
    
print(ChaiUtils.is_valid_size("Medium"))