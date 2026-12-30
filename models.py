from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase,Mapped, mapped_column

class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

class Tel(db.Model):
    id:Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    fname:Mapped[str]
    lname:Mapped[str]
    tel:Mapped[str]
