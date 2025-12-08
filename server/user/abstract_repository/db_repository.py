from abc import ABC, abstractmethod

class AbstractRepository(ABC):
    @abstractmethod
    async def create(self, data):
        pass

    @abstractmethod
    def get(self, id):
        pass

    @abstractmethod
    def update(self, id, data):
        pass

    @abstractmethod
    def delete(self, id):
        pass
    