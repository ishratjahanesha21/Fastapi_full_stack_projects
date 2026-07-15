from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from typing import Optional

class Base(DeclarativeBase):
    pass

class Note(Base):

    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[Optional[str]] = mapped_column(String, default='')
    note_body: Mapped[Optional[str]] = mapped_column(String, default='')

    def __repr__(self):
        return f'Note(id={self.id}, title={self.title}, note_body={self.note_body})'