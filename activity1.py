# Parent class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage  # encapsulated (private)

    def call(self, number):
        print(f"Calling {number} from {self.model}...")

    def get_storage(self):
        return self.__storage


# Child class (Inheritance)
class SmartPhoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"Taking a photo with {self.camera_megapixels}MP camera!")


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S22", "256GB")
phone2 = SmartPhoneWithCamera("Apple", "iPhone 14", "512GB", 48)

phone1.call("123-456-789")
print("Storage:", phone1.get_storage())

phone2.call("987-654-321")
phone2.take_photo()
print("Storage:", phone2.get_storage())
