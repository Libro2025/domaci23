class Car:

    allowed_brands = ['Opel', 'Suzuki', 'BMW']

    allowed_models = {
        'Opel': {"Opel Corsa", "Opel Astra", "Opel Mokka"},
        'Suzuki': {"Swift", "Vitara"},
        'BMW': {"M3", "GLK"}
    }

    def __init__(self):
        self.__brand = None
        self.__model = None


    @property
    def brand(self):
        return self.__brand

    @brand.setter
    def brand(self, brand):

        if brand not in Car.allowed_brands:
            raise ValueError(f"Brand '{brand}' nije dozvoljen! Dozvoljeni su: {Car.allowed_brands}")

        self.__brand = brand
        print(f"Brand postavljen: {brand}")

    @property
    def model(self):
        return self.__model

    @model.setter
    def model(self, model):
        if model not in Car.allowed_models[self.__brand]:
            print(f"Model {model} nije dozvoljen za {self.__brand}!")
            return

        self.__model = model
        print(f"Model postavljen: {model}")




car = Car()
car.brand = 'Opel'
car.model = 'Opel Astra'