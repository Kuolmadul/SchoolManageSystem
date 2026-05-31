"""
models.py
Simple data classes for type hinting and clean data passing between UI and DB.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Learner:
    first_name: str
    surname: str
    date_of_birth: str
    grade: str
    id: Optional[int] = None


@dataclass
class Subject:
    subject_code: str
    subject_title: str
    id: Optional[int] = None


@dataclass
class Teacher:
    first_name: str
    last_name: str
    subject_id: int
    email: str = ""
    phone: str = ""
    qualification: str = ""
    id: Optional[int] = None


@dataclass
class NextOfKin:
    name: str
    learner_id: int
    phone: str = ""
    relationship: str = ""
    email: str = ""
    address: str = ""
    id: Optional[int] = None


@dataclass
class Exam:
    learner_id: int
    subject_id: int
    score: float
    exam_date: str = ""
    max_score: float = 100.0
    remarks: str = ""
    id: Optional[int] = None

