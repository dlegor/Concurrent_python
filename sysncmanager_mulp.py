from multiprocessing.managers import SyncManager

class MyData:
    def __init__(self):
        self.value = 0
    def add(self, n):
        self.value += n
    def get(self):
        return self.value

# Register the custom class with a SyncManager
class CustomManager(SyncManager):
    pass

CustomManager.register('MyData', MyData)

if __name__ == "__main__":
    with CustomManager() as manager:
        # Create a proxy for the shared MyData object
        shared_obj = manager.MyData()
        shared_obj.add(10)
        print(f"Shared value: {shared_obj.get()}")
