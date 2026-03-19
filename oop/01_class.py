class Chai:
    temperature = "Hot"
print(type(Chai))

#Attribute shadowing
object_1 = Chai()
object_1.temperature = "Mild"
object_1.cup = "Full"
print("Object_1 temp", object_1.temperature)
print("Object_1 cup", object_1.cup)
print("Call from class", Chai.temperature)

del object_1.temperature
#default fallback value is present so that is shadowing
print("After deletion of object1.temperature", object_1.temperature)
del object_1.cup
print("Object_1 cup after deletion", object_1.cup)

