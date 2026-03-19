class ChaiUtils:

    @staticmethod
    def clean_ingredients(text):
        return [item.strip() for item in text.split(",")]
    
raw = "water , milk , ginger   , clove"

obj = ChaiUtils()
obj.clean_ingredients(raw)

#static methods do not required object creation, it can be directly called
cleaned = ChaiUtils.clean_ingredients(raw)
print(cleaned)

#@staticmethod is decorator
#we cannot have more tah  1 constructor
