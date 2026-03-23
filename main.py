# object oriented programming
from pyscript import display, document

#class Section: # creating class
    #def __init__(self, numstudents, name, level, adviser):
        #self.numstudents = numstudents # attributes
        #self.name = name
        #self.level = level
        #self.advisor = adviser


# instantiating an object
#topaz = Section(24, 'Topaz', 10, 'Mr Cortez')
#sapphire = Section(25, 'Sapphire', 10, 'Mr De Guzman')

#display(f'{topaz.level}{topaz.name} is part of the Red Bulldogs.', target='output')
#display(f'{sapphire.level}{sapphire.name} is part of the Green Hornets.', target='output')

# child classes and inheritance

#class Dog:
    #def __init__(self, breed, age, name, owner):
        #self.breed = breed
        #self.age = age
        #self.name = name
        #self.owner = owner

    #def bark(self): # creating methods
        #display('Arf'*3, target='output')


#labrador = Dog('Labrador', 12, 'Cookie', 'Damian')
#labrador.bark()
#goldie = Dog('Golden Retriever', 5, 'Sunny', 'Shane')


#display(f'{labrador.owner} and {labrador.name} are out walking.', target='output')
#display(f'{goldie.owner} and {goldie.name} are playing fetch.', target='output')

# child class
#class GermanShepherd(Dog):
    #pass

#labrador = GermanShepherd('German Shepherd', 10, 'Brutus', 'Alex')
#display(f'{labrador.owner} and {labrador.name} are playing fetch.', target='output')

class FrenchBulldog():
    def __init__(self, age, name, owner):
        self.age = age
        self.name = name
        self.owner = owner

class Breed(FrenchBulldog):
    def __init__(self, breed):
        self.breed = breed

def info_show(e):
    breed = document.getElementById('input1').value
    age = document.getElementById('input2').value
    name = document.getElementById('input3').value
    owner = document.getElementById('input4').value

    dog1 = FrenchBulldog(age, name, owner)
    dog2 = Breed(breed)

    display(f'{dog1.name} is a {dog1.age} year old {dog2.breed} owned by {dog1.owner}.', target='output')
    
