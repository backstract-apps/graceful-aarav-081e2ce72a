from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_departments(db: Session):

    query = db.query(models.Departments)

    departments_all = query.all()
    departments_all = (
        [new_data.to_dict() for new_data in departments_all]
        if departments_all
        else departments_all
    )
    res = {
        "departments_all": departments_all,
    }
    return res


async def get_departments_department_id(db: Session, department_id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.department_id == department_id))

    departments_one = query.first()

    departments_one = (
        (
            departments_one.to_dict()
            if hasattr(departments_one, "to_dict")
            else vars(departments_one)
        )
        if departments_one
        else departments_one
    )

    res = {
        "departments_one": departments_one,
    }
    return res


async def put_departments_department_id(
    db: Session, raw_data: schemas.PutDepartmentsDepartmentId
):
    department_id: int = raw_data.department_id
    name: str = raw_data.name

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.department_id == department_id))
    departments_edited_record = query.first()

    if departments_edited_record:
        for key, value in {"name": name, "department_id": department_id}.items():
            setattr(departments_edited_record, key, value)

        db.commit()
        db.refresh(departments_edited_record)

        departments_edited_record = (
            departments_edited_record.to_dict()
            if hasattr(departments_edited_record, "to_dict")
            else vars(departments_edited_record)
        )
    res = {
        "departments_edited_record": departments_edited_record,
    }
    return res


async def delete_departments_department_id(db: Session, department_id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.department_id == department_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        departments_deleted = record_to_delete.to_dict()
    else:
        departments_deleted = record_to_delete
    res = {
        "departments_deleted": departments_deleted,
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )
    res = {
        "students_all": students_all,
    }
    return res


async def get_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "students_one": students_one,
    }
    return res


async def put_students_student_id(db: Session, raw_data: schemas.PutStudentsStudentId):
    student_id: int = raw_data.student_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    gender: str = raw_data.gender
    department_id: int = raw_data.department_id
    password: str = raw_data.password

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "email": email,
            "gender": gender,
            "password": password,
            "full_name": full_name,
            "student_id": student_id,
            "department_id": department_id,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )
    res = {
        "students_edited_record": students_edited_record,
    }
    return res


async def delete_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete
    res = {
        "students_deleted": students_deleted,
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    gender: str = raw_data.gender
    department_id: int = raw_data.department_id
    password: str = raw_data.password

    record_to_be_added = {
        "email": email,
        "gender": gender,
        "password": password,
        "full_name": full_name,
        "department_id": department_id,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_departments(db: Session, raw_data: schemas.PostDepartments):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_departments = models.Departments(**record_to_be_added)
    db.add(new_departments)
    db.commit()
    db.refresh(new_departments)
    departments_inserted_record = new_departments.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res
