class Chai:

    def __init__(self, type_, strength):
        self.type = self.type_
        self.strength = strength

#code duplication
#class GingerChai(Chai):        
#        def __init__(self, type_, strength, spice_level):
#             self.type = self.type_
#             self.strength = strength
#             self.spice_level = spice_level

#class GingerChai(Chai):
#    def __init__(self, type_, strength, spice_level):
#        Chai.__init__(self, type_, strength) #explicit call
#        self.spice_level = spice_level

class GingerChai(Chai):
    def __init__(self, type_, strength, spice_level):
        super().__init__(type_, strength)
        self.spice_level = spice_level