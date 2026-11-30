
from abc import ABC, abstractmethod



class Database(ABC):

    @abstractmethod
    def save(self, *args, **kwargs):
        raise NotImplementedError


class PostgresDatabase(Database):
    def save(self, user):
        print("Сохранил в Postgres")


class MySQLDatabase(Database):
    def save(self, user):
        print("Сохранил в MySQL")


class OracleDatabase(Database):
    def save(self, user):
        print("Сохранил в Oracle")



class UserService:
    def __init__(self, database: Database | None = None):
        self.database = database if database else PostgresDatabase()

    def save_user(self, user):
        self.database.save(user)



service1 = UserService(PostgresDatabase())
service2 = UserService(MySQLDatabase())
service3 = UserService(OracleDatabase())
service4 = UserService()


