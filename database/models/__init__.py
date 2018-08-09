from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

from .banks import BankModel
from .accounts import AccountModel
from .categories import CategoryModel
from .payees import PayeeModel
