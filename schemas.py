from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AiModels(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    original_format: Optional[str]=None
    file_path: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAiModels(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    original_format: Optional[str]=None
    file_path: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class QuantizationJobs(BaseModel):
    model_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    target_precision: Optional[str]=None
    output_file_path: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadQuantizationJobs(BaseModel):
    model_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    target_precision: Optional[str]=None
    output_file_path: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class JobMetrics(BaseModel):
    job_id: Optional[Union[int, float]]=None
    accuracy_loss: Optional[float]=None
    latency_gain_pct: Optional[float]=None
    quantized_size_bytes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadJobMetrics(BaseModel):
    job_id: Optional[Union[int, float]]=None
    accuracy_loss: Optional[float]=None
    latency_gain_pct: Optional[float]=None
    quantized_size_bytes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CalibrationFiles(BaseModel):
    job_id: Optional[Union[int, float]]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCalibrationFiles(BaseModel):
    job_id: Optional[Union[int, float]]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostQuantizationJobs(BaseModel):
    model_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    target_precision: Optional[str]=None
    output_file_path: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutQuantizationJobsId(BaseModel):
    id: Union[int, float] = Field(...)
    model_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    target_precision: Optional[str]=None
    output_file_path: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostJobMetrics(BaseModel):
    job_id: Optional[Union[int, float]]=None
    accuracy_loss: Optional[Any]=None
    latency_gain_pct: Optional[Any]=None
    quantized_size_bytes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutJobMetricsId(BaseModel):
    id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    accuracy_loss: Optional[Any]=None
    latency_gain_pct: Optional[Any]=None
    quantized_size_bytes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCalibrationFiles(BaseModel):
    job_id: Optional[Union[int, float]]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiModels(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    original_format: Optional[str]=None
    file_path: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiModelsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    original_format: Optional[str]=None
    file_path: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCalibrationFilesId(BaseModel):
    id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetQuantizationJobsIdQueryParams(BaseModel):
    """Query parameter validation for get_quantization_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetJobMetricsIdQueryParams(BaseModel):
    """Query parameter validation for get_job_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteJobMetricsIdQueryParams(BaseModel):
    """Query parameter validation for delete_job_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteQuantizationJobsIdQueryParams(BaseModel):
    """Query parameter validation for delete_quantization_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCalibrationFilesIdQueryParams(BaseModel):
    """Query parameter validation for get_calibration_files_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiModelsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_models_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiModelsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_models_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCalibrationFilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_calibration_files_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
