from abc import ABC, abstractmethod

class BaseExpectation(ABC):
    def __init__(self, config):
        self.config = config

    @abstractmethod
    def validate(self, df):
        pass

    def result(self, success, observed):
        return {
            "expectation_type": self.__class__.__name__,
            "config": self.config,
            "success": bool(success),  
            "observed_value": observed
        }
