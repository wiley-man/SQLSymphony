"""Module of class for simulating a sales data"""

import pathlib

pathlib.sys.path.append(str(pathlib.Path(__file__).parent.parent.parent))

from sqllib.composer.abstracts import BaseComposer
from dataclasses import dataclass
from faker import Faker as fake
import time


class BasicSaleComposer(BaseComposer):
    """
    This Composer supports a normalized set of methods inherited from BaseComposer class to generate basic sales data
    """

    @dataclass
    class BasicSaleModel:
        """Inner class to define data model for a sale"""

        id: int
        time: time.time
        name: str | None
        gender: str | None
        age: str | None
        city: str | None
        location: str | None
        purchases: list | None
        total: float | None

    @dataclass
    class BasicSalesItemModel:
        """Inner class to define data model for a sale"""

        type: str
        desc: str
        price: float
        variety: str | None

    fake = fake(None)

    ages: tuple[str] = ("Child", "teenager", "adult", "Older Adult", None)

    facilities: tuple[str] = ("Mall", "Plaza", "Building", None)

    locations: tuple[str] = ("New York new York", "Chicago Illinois", None)

    max_items: int = 5

    varieties: tuple[str] = ("black", "Tan", "grey", None)

    has_varieties: tuple[str] = ("shirts", "pants")

    inventory: dict[dict[str, float]] = {
        "shirts": {"botton down": 20.00, "sweater": 30.00},
        "pants": {"shorts": 15.50, "regular": 20.00},
        "other": {"paper": 3.00, "pen": 1.50},
    }

    def __init__(self, seed: int | None = None):
        """Constructor for BasicSaleComposer class

        Args:
            seed (int | None, optional): This seen is passed to faker in to provide uniform and predicable datageneration. Defaults to None and will class have completely random data on each call.
        """

        fake.seed(seed)

        # create monotonic counter for sale id(s)
        self._id = 0

        # setup typing hinting for base sale model
        self._data: BasicSaleComposer.BasicSalesModel = None

        # setup typing hinting for base sales item model
        self._items: list[BasicSaleComposer.BasicSalesItemModel] = None

    def _name_provider(self, gender: str | None = None) -> str | None:
        """Provides a random first name based the gender

        Args:
            gender (str | None, optional): determines gender of randomly chosen name. Defaults to None.

        Returns:
            str: First name or None randomly, if gender is None name is None
        """

        name = None

        if gender == None:
            return name

        if self.fake.random_element((True, False)):
            if gender == "female":
                return self.fake.first_name_female()
            else:
                return self.fake.first_name_male()

        return name

    def _company_data_provider(self, merge: bool = False) -> tuple:
        """Provides a random facility and location using the class variables.

        Args:
            merge (bool, optional): zips locations and facilites into a single list and then makes random choice from that list, Defaults to False.

        Raises:
            TypeError: facilities must be of types str | tuple[str] | None
            TypeError: locations must be of types str | tuple[str] | None

        Returns:
            tuple: facility and location
        """

        # return None if class variables locations and facilites are set to None
        if self.locations == None and self.facilities == None:
            return None

        # if merge is True zip locations and facilities class variables and return random choice from merged list
        if merge:
            facility = self.fake.random_element(
                list(zip(self.facilities, self.locations))
            )
            return (facility[0], facility[1])

        # make random choice for facilities and locations independantly
        facility = ""
        if self.facilities != None:
            if isinstance(self.facilities, str):
                facility = self.facilities
            elif isinstance(self.facilities, tuple):
                facility = self.fake.random_element(self.facilities)
            else:
                raise TypeError("facilities must be of types str | tuple[str] | None")

        city = ""
        if self.locations != None:
            if isinstance(self.locations, str):
                city = self.locations
            elif isinstance(self.locations, tuple):
                city = self.fake.random_element(self.locations)
            else:
                raise TypeError("locations must be of types str | tuple[str] | None")

        # return tuple made from independant choices above
        return (facility, city)

    def _items_provider(self) -> list[dict[dict[str, float]]] | dict[str, float]:
        """Provides a variable list of invetory items lated to a sale

        Returns:
            list[dict[dict[str, float]]] | dict[str,float]: variable of list of items or single item dictionary
        """
        purchases = []

        for _ in range(self.fake.random_int(min=1, max=self.max_items)):
            item = {}

            item["type"] = self.fake.random_element(self.inventory.keys())
            item["desc"] = self.fake.random_element(self.inventory[item["type"]].keys())
            item["price"] = self.inventory[item["type"]][item["desc"]]

            if item["type"] in self.has_varieties:
                item["variety"] = self.fake.random_element(self.varieties)

            purchases.append(item)

        return purchases

    def _purchaser_builder(self) -> list:
        """Generate a new purchaser data

        Returns:
            list: list containing random age, gender and name
        """

        purchaser = []

        age = self.fake.random_element(self.ages)
        purchaser.append(age)

        gender = self.fake.random_element(["male", "female"])
        purchaser.append(gender)

        name = self._name_provider(gender)
        purchaser.append(name)

        return purchaser

    def _sale_builder(self, merge: bool = False) -> dict:
        """Generates a dictionary of elements needed for instancing BasicSalesModel class

        Args:
            merge (bool, optional): zips locations and facilites into a single list and then makes random choice from that list, Defaults to False.

        Returns:
            dict: random sales data
        """

        # increment montonic id counter
        self._id += 1

        # get purchaser iformation
        purchaser = self._purchaser_builder()

        # get location infoarmation
        company = self._company_data_provider(merge)
        
        purchases = self._items_provider()
        
        total = sum([i['price'] for i in purchases])

        # build sales data dictionary
        data = {
            "id": self._id,
            "time": time.strftime(
                "%Y-%m-%d %H:%M:%S",
                fake(None).date_time_this_year(True, True).timetuple(),
            ),
            "age": purchaser[0],
            "gender": purchaser[1],
            "name": purchaser[2],
            "location": company[0],
            "city": company[1],
            "purchases": purchases,
            "total": total
        }

        return data

    def raw_data(self, num: int | None = None, merge: bool = False) -> dict | list:
        """Generates sales data as a Python Dictionary suitable for use with Pandas library

        Args:
            num (int | None, optional): Determes the number of sales items returned. Defaults to None.

            merge (bool, optional): zips locations and facilites into a single list and then makes random choice from that list, Defaults to False.

        Returns:
            dict | list: random sales data
        """

        # determine the amount of records to generate
        num = num if isinstance(num, int) else 1

        # generate sales data
        sales = []
        for _ in range(num):
            data = self._sale_builder()
            sale = BasicSaleComposer.BasicSaleModel(**data).__dict__
            sales.append(sale)

        # reset monotonic id counter
        self._id = 0

        # send back single sale or list of sales based on records requested
        return sales[0] if num == 1 else sales

    def _field_parser(self, field: any) -> str:

        field_str: str = str(field)

        nullable = "NOT NULL"
        f_type = "{{unknown_type}}"

        if "|" in field_str:
            _type, _null = field_str.split("|")
            f_type = _type.strip()
            nullable = "NULL" if "None" in _null else "NOT NULL"

        if "class" in field_str:
            f_type = field_str.split(" ")[1].strip("'>")
            nullable = "NULL" if "None" in field_str else "NOT NULL"
            
        if "time" in field_str:
            nullable = "NULL" if "None" in field_str else "NOT NULL"
            f_type = "timestamp" 

        return f"{f_type} {nullable}"

    def _ddl_provider(self, class_model: object) -> str:

        ddl_str = f"--- database ddl for {class_model.__name__} ---\n"

        ddl_str += (
            f"CREATE TABLE IF NOT EXISTS {class_model.__name__.split('Model')[0]} (\n"
        )
        
        fields: dict = class_model.__dict__["__annotations__"]
        
        f = []
        for key in fields.keys():
            if "list" not in str(fields[key]):
                f.append(key + " " + self._field_parser(fields[key]))
            
        fs = ",\n\t".join(f)
        
        ddl_str += f"\t{fs}\n);\n"

        ddl_str += (
            f"\n--- DROP TABLE IF NOT EXISTS {class_model.__name__.split('Model')[0]};"
        )

        return ddl_str

    def ddl(self) -> str:
        """Provides sql representation of data element(s) definitions (DDL)

        Returns:
            str: returm CREATE TABLE and DROP TABLE sql statements, DROP is commented out
        """

        ddl_str = ""

        for model in [
            model
            for name, model in BasicSaleComposer.__dict__.items()
            if "Model" in name
        ]:
            ddl_str += self._ddl_provider(model) + "\n\n"

        return ddl_str.rstrip("\n\n")

    def dml(self):

        raise NotImplementedError("dml method is not implemented at this time")


# quick simple testing frame
if __name__ == "__main__":
    from pprint import pprint
    composer = BasicSaleComposer(0)
    pprint(composer.raw_data(10,))
    print("\n" + composer.ddl())
