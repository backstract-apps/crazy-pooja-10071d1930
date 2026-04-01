from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_quantization_jobs(request: Request, db: Session):

    query = db.query(models.QuantizationJobs)

    quantization_jobs_all = query.all()
    quantization_jobs_all = (
        [new_data.to_dict() for new_data in quantization_jobs_all]
        if quantization_jobs_all
        else quantization_jobs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quantization_jobs_all": quantization_jobs_all},
    }
    return res


async def get_quantization_jobs_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.QuantizationJobs)
    query = query.filter(and_(models.QuantizationJobs.id == id))

    quantization_jobs_one = query.first()

    quantization_jobs_one = (
        (
            quantization_jobs_one.to_dict()
            if hasattr(quantization_jobs_one, "to_dict")
            else vars(quantization_jobs_one)
        )
        if quantization_jobs_one
        else quantization_jobs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quantization_jobs_one": quantization_jobs_one},
    }
    return res


async def post_quantization_jobs(
    request: Request,
    db: Session,
    raw_data: schemas.PostQuantizationJobs,
):
    model_id: Union[int, float] = raw_data.model_id
    status: str = raw_data.status
    target_precision: str = raw_data.target_precision
    output_file_path: str = raw_data.output_file_path
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "model_id": model_id,
        "created_at_dt": created_at_dt,
        "output_file_path": output_file_path,
        "target_precision": target_precision,
    }
    new_quantization_jobs = models.QuantizationJobs(**record_to_be_added)
    db.add(new_quantization_jobs)
    db.commit()
    # db.refresh(new_quantization_jobs)
    quantization_jobs_inserted_record = new_quantization_jobs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "quantization_jobs_inserted_record": quantization_jobs_inserted_record
        },
    }
    return res


async def put_quantization_jobs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutQuantizationJobsId,
):
    id: Union[int, float] = raw_data.id
    model_id: Union[int, float] = raw_data.model_id
    status: str = raw_data.status
    target_precision: str = raw_data.target_precision
    output_file_path: str = raw_data.output_file_path
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.QuantizationJobs)
    query = query.filter(and_(models.QuantizationJobs.id == id))
    quantization_jobs_edited_record = query.first()

    if quantization_jobs_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "model_id": model_id,
            "created_at_dt": created_at_dt,
            "output_file_path": output_file_path,
            "target_precision": target_precision,
        }.items():
            setattr(quantization_jobs_edited_record, key, value)

        db.commit()

        # db.refresh(quantization_jobs_edited_record)

        quantization_jobs_edited_record = (
            quantization_jobs_edited_record.to_dict()
            if hasattr(quantization_jobs_edited_record, "to_dict")
            else vars(quantization_jobs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quantization_jobs_edited_record": quantization_jobs_edited_record},
    }
    return res


async def get_job_metrics(request: Request, db: Session):

    query = db.query(models.JobMetrics)

    job_metrics_all = query.all()
    job_metrics_all = (
        [new_data.to_dict() for new_data in job_metrics_all]
        if job_metrics_all
        else job_metrics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_metrics_all": job_metrics_all},
    }
    return res


async def get_job_metrics_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.JobMetrics)
    query = query.filter(and_(models.JobMetrics.id == id))

    job_metrics_one = query.first()

    job_metrics_one = (
        (
            job_metrics_one.to_dict()
            if hasattr(job_metrics_one, "to_dict")
            else vars(job_metrics_one)
        )
        if job_metrics_one
        else job_metrics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_metrics_one": job_metrics_one},
    }
    return res


async def post_job_metrics(
    request: Request,
    db: Session,
    raw_data: schemas.PostJobMetrics,
):
    job_id: Union[int, float] = raw_data.job_id
    accuracy_loss: float = raw_data.accuracy_loss
    latency_gain_pct: float = raw_data.latency_gain_pct
    quantized_size_bytes: Union[int, float] = raw_data.quantized_size_bytes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "job_id": job_id,
        "accuracy_loss": accuracy_loss,
        "created_at_dt": created_at_dt,
        "latency_gain_pct": latency_gain_pct,
        "quantized_size_bytes": quantized_size_bytes,
    }
    new_job_metrics = models.JobMetrics(**record_to_be_added)
    db.add(new_job_metrics)
    db.commit()
    # db.refresh(new_job_metrics)
    job_metrics_inserted_record = new_job_metrics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_metrics_inserted_record": job_metrics_inserted_record},
    }
    return res


async def put_job_metrics_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutJobMetricsId,
):
    id: Union[int, float] = raw_data.id
    job_id: Union[int, float] = raw_data.job_id
    accuracy_loss: float = raw_data.accuracy_loss
    latency_gain_pct: float = raw_data.latency_gain_pct
    quantized_size_bytes: Union[int, float] = raw_data.quantized_size_bytes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.JobMetrics)
    query = query.filter(and_(models.JobMetrics.id == id))
    job_metrics_edited_record = query.first()

    if job_metrics_edited_record:
        for key, value in {
            "id": id,
            "job_id": job_id,
            "accuracy_loss": accuracy_loss,
            "created_at_dt": created_at_dt,
            "latency_gain_pct": latency_gain_pct,
            "quantized_size_bytes": quantized_size_bytes,
        }.items():
            setattr(job_metrics_edited_record, key, value)

        db.commit()

        # db.refresh(job_metrics_edited_record)

        job_metrics_edited_record = (
            job_metrics_edited_record.to_dict()
            if hasattr(job_metrics_edited_record, "to_dict")
            else vars(job_metrics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_metrics_edited_record": job_metrics_edited_record},
    }
    return res


async def delete_job_metrics_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.JobMetrics)
    query = query.filter(and_(models.JobMetrics.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        job_metrics_deleted = record_to_delete.to_dict()
    else:
        job_metrics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_metrics_deleted": job_metrics_deleted},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_quantization_jobs_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.QuantizationJobs)
    query = query.filter(and_(models.QuantizationJobs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        quantization_jobs_deleted = record_to_delete.to_dict()
    else:
        quantization_jobs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quantization_jobs_deleted": quantization_jobs_deleted},
    }
    return res


async def get_calibration_files(request: Request, db: Session):

    query = db.query(models.CalibrationFiles)

    calibration_files_all = query.all()
    calibration_files_all = (
        [new_data.to_dict() for new_data in calibration_files_all]
        if calibration_files_all
        else calibration_files_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calibration_files_all": calibration_files_all},
    }
    return res


async def get_calibration_files_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.CalibrationFiles)
    query = query.filter(and_(models.CalibrationFiles.id == id))

    calibration_files_one = query.first()

    calibration_files_one = (
        (
            calibration_files_one.to_dict()
            if hasattr(calibration_files_one, "to_dict")
            else vars(calibration_files_one)
        )
        if calibration_files_one
        else calibration_files_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calibration_files_one": calibration_files_one},
    }
    return res


async def post_calibration_files(
    request: Request,
    db: Session,
    raw_data: schemas.PostCalibrationFiles,
):
    job_id: Union[int, float] = raw_data.job_id
    file_path: str = raw_data.file_path
    file_type: str = raw_data.file_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "job_id": job_id,
        "file_path": file_path,
        "file_type": file_type,
        "created_at_dt": created_at_dt,
    }
    new_calibration_files = models.CalibrationFiles(**record_to_be_added)
    db.add(new_calibration_files)
    db.commit()
    # db.refresh(new_calibration_files)
    calibration_files_inserted_record = new_calibration_files.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "calibration_files_inserted_record": calibration_files_inserted_record
        },
    }
    return res


async def get_ai_models(request: Request, db: Session):

    query = db.query(models.AiModels)

    ai_models_all = query.all()
    ai_models_all = (
        [new_data.to_dict() for new_data in ai_models_all]
        if ai_models_all
        else ai_models_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_all": ai_models_all},
    }
    return res


async def get_ai_models_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AiModels)
    query = query.filter(and_(models.AiModels.id == id))

    ai_models_one = query.first()

    ai_models_one = (
        (
            ai_models_one.to_dict()
            if hasattr(ai_models_one, "to_dict")
            else vars(ai_models_one)
        )
        if ai_models_one
        else ai_models_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_one": ai_models_one},
    }
    return res


async def post_ai_models(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiModels,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    original_format: str = raw_data.original_format
    file_path: str = raw_data.file_path
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "file_path": file_path,
        "created_at_dt": created_at_dt,
        "original_format": original_format,
    }
    new_ai_models = models.AiModels(**record_to_be_added)
    db.add(new_ai_models)
    db.commit()
    # db.refresh(new_ai_models)
    ai_models_inserted_record = new_ai_models.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_inserted_record": ai_models_inserted_record},
    }
    return res


async def put_ai_models_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiModelsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    original_format: str = raw_data.original_format
    file_path: str = raw_data.file_path
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AiModels)
    query = query.filter(and_(models.AiModels.id == id))
    ai_models_edited_record = query.first()

    if ai_models_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "file_path": file_path,
            "created_at_dt": created_at_dt,
            "original_format": original_format,
        }.items():
            setattr(ai_models_edited_record, key, value)

        db.commit()

        # db.refresh(ai_models_edited_record)

        ai_models_edited_record = (
            ai_models_edited_record.to_dict()
            if hasattr(ai_models_edited_record, "to_dict")
            else vars(ai_models_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_edited_record": ai_models_edited_record},
    }
    return res


async def delete_ai_models_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AiModels)
    query = query.filter(and_(models.AiModels.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_models_deleted = record_to_delete.to_dict()
    else:
        ai_models_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_deleted": ai_models_deleted},
    }
    return res


async def put_calibration_files_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCalibrationFilesId,
):
    id: Union[int, float] = raw_data.id
    job_id: Union[int, float] = raw_data.job_id
    file_path: str = raw_data.file_path
    file_type: str = raw_data.file_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CalibrationFiles)
    query = query.filter(and_(models.CalibrationFiles.id == id))
    calibration_files_edited_record = query.first()

    if calibration_files_edited_record:
        for key, value in {
            "id": id,
            "job_id": job_id,
            "file_path": file_path,
            "file_type": file_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(calibration_files_edited_record, key, value)

        db.commit()

        # db.refresh(calibration_files_edited_record)

        calibration_files_edited_record = (
            calibration_files_edited_record.to_dict()
            if hasattr(calibration_files_edited_record, "to_dict")
            else vars(calibration_files_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calibration_files_edited_record": calibration_files_edited_record},
    }
    return res


async def delete_calibration_files_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.CalibrationFiles)
    query = query.filter(and_(models.CalibrationFiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        calibration_files_deleted = record_to_delete.to_dict()
    else:
        calibration_files_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"calibration_files_deleted": calibration_files_deleted},
    }
    return res
