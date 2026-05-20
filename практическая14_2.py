class Restaurant():
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Кухня: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"Ресторан {self.restaurant_name} открыт!")

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, flavors, types, location, worktime):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors
        self.types = types
        self.location = location
        self.worktime = worktime

    def where_and_when(self):
        print(f'Работаем в городе {self.location} {self.worktime}')

    def flavors_list(self):
        print('Виды мороженого:')
        for item in self.flavors:
            print(item)

    def add_flavor(self):
        new_flavors = input('Какие вкусы добавить? ')
        new_flavors_list = new_flavors.split(', ')
        for item in new_flavors_list:
            self.flavors.append(item)
        print('Новый список видов мороженого:')
        for item in self.flavors:
            print(item)

    def delite_flavor(self):
        del_flavors = input('Какие вкусы удалить? ')
        new_flavors_list = del_flavors.split(', ')
        for item in new_flavors_list:
            self.flavors.remove(item)
        print('Новый список видов мороженого:')
        for item in self.flavors:
            print(item)

    def available(self):
        is_or_not = input('Какое мороженое желаете? ')
        if is_or_not in self.flavors:
            print('В наличии')
        else:
            print('Нет в наличии')

    def types_list(self):
        print('Типы мороженого:')
        for item in self.types:
            print(item)

    def add_type(self):
        new_types = input('Какие типы мороженого добавить? ')
        new_types_list = new_types.split(', ')
        for item in new_types_list:
            self.types.append(item)
        print('Новый список типов мороженого:')
        for item in self.types:
            print(item)

    def delite_type(self):
        del_types = input('Какие типы удалить? ')
        new_types_list = del_types.split(', ')
        for item in new_types_list:
            self.types.remove(item)
        print('Новый список типов мороженого:')
        for item in self.types:
            print(item)


flavors_list = ["пломбир", "крем брюле", "шоколадное", "клубничное", "фисташковое"]
types_list = ["эскимо", "в вафельном стаканчике", "в рожке"]
newRestaurant = IceCreamStand("Отмороженое", "Кафе-мороженое", flavors_list, types_list, "Санкт-Петербург", "с 10 до 22")
newRestaurant.describe_restaurant()
newRestaurant.flavors_list()
newRestaurant.types_list()
newRestaurant.where_and_when()
newRestaurant.add_flavor()
newRestaurant.delite_flavor()
newRestaurant.available()
newRestaurant.add_type()
newRestaurant.delite_type()