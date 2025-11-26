from datetime import datetime
from pydantic import BaseModel
from sqlmodel import Field, SQLModel, JSON, Column
from typing import List


class Project(SQLModel, table=True):
    __tablename__ = "projects"

    id_project: int | None = Field(default=None, primary_key=True)
    title: str | None = Field(default=None, max_length=255)
    description: str | None = Field(default=None, max_length=1000)
    areas: List[str] | None = Field(default=None, sa_column=Column(JSON))
    keywords: List[str] | None = Field(default=None, sa_column=Column(JSON))
    technologies: List[str] | None = Field(default=None, sa_column=Column(JSON))
    link_banner: str | None = Field(default=None, max_length=255)
    link_demo: str | None = Field(default=None, max_length=255)
    link_repo: str | None = Field(default=None, max_length=255)
    is_published: bool = Field(default=False)
    created_at: datetime | None = Field(default=None)
    is_deleted: bool = Field(default=False)

class ProjectCreate(BaseModel):
    title: str
    description: str
    areas: List[str] | None = None
    keywords: List[str] | None = None
    technologies: List[str] | None = None
    link_banner: str | None = None
    link_demo: str | None = None
    link_repo: str | None = None
    is_published: bool = False
    created_at: datetime | None = None