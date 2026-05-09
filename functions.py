from db import galleries,cars

def createCar():
    car= input("Enter car name: ")
    cars.append(car)
    return car

def updateCar(car):
    car_index=cars.index(car)
    cars[car_index]=input("Enter new car name: ")

def printCar(car):
    car_index=cars.index(car)
    print(cars[car_index])
    return car_index

def createCarGallery():
    id=len(galleries)
    galleries.append([id])

def addCarInGallery(gallery, car):
    galleries[gallery].append(car)

def updateGallery(gallery):
    galleries[gallery][0]=int(input("Enter new id: "))

def removeCarFromGallery(gallery, student):
    galleries[gallery].remove(student)
    return True

def printCarGallery(gallery):
    print(galleries[gallery])
