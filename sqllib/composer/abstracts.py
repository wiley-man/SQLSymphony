from abc import ABC, abstractmethod


class BaseComposer(ABC):
    """Base class for generating Database like data elements"""

    @abstractmethod
    def raw_data(self):
        """Generate Pyhonic style data element(s)"""
        pass

    def ddl(self):
        """Provides sql representation of data element(s) definitions (DDL)"""
        pass

    def dml(self):
        """Generates sql style representations data element inserts (DML)"""
        pass
