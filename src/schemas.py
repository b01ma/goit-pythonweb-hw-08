from datetime import date, datetime
from typing import Generic, List, Optional, TypeVar

from pydantic import BaseModel, EmailStr, Field, field_validator


T = TypeVar("T")


class ContactBase(BaseModel):
    """Base schema for contact data."""

    first_name: str = Field(..., min_length=1, max_length=50, description="First name")
    last_name: str = Field(..., min_length=1, max_length=50, description="Last name")
    email: EmailStr = Field(..., description="Email address")
    phone: str = Field(..., min_length=10, max_length=20, description="Phone number")
    birthday: date = Field(..., description="Birthday in YYYY-MM-DD format")
    additional_data: Optional[str] = Field(None, max_length=500, description="Additional info")

    @field_validator("birthday")
    @classmethod
    def validate_birthday(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("Birthday must not be in the future")
        return value


class ContactCreate(ContactBase):
    """Schema for creating a new contact."""

    pass


class ContactUpdate(BaseModel):
    """Schema for updating a contact."""

    first_name: Optional[str] = Field(None, min_length=1, max_length=50)
    last_name: Optional[str] = Field(None, min_length=1, max_length=50)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=10, max_length=20)
    birthday: Optional[date] = None
    additional_data: Optional[str] = Field(None, max_length=500)

    @field_validator("birthday")
    @classmethod
    def validate_birthday(cls, value: Optional[date]) -> Optional[date]:
        if value is not None and value > date.today():
            raise ValueError("Birthday must not be in the future")
        return value


class ContactResponse(ContactBase):
    """Schema for contact response."""

    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaginationParams(BaseModel):
    """Schema for pagination parameters."""

    skip: int = Field(0, ge=0, description="Number of items to skip")
    limit: int = Field(10, ge=1, le=100, description="Number of items to return")


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response schema."""

    data: List[T]
    total: int = Field(..., ge=0, description="Total number of items")
    skip: int = Field(..., ge=0, description="Number of items skipped")
    limit: int = Field(..., ge=1, description="Items per page")

    @property
    def pages(self) -> int:
        """Calculate total number of pages."""
        return (self.total + self.limit - 1) // self.limit


class MessageResponse(BaseModel):
    """Schema for simple message responses."""

    message: str
    detail: Optional[str] = None


class ErrorResponse(BaseModel):
    """Schema for error responses."""

    error: str
    detail: Optional[str] = None
    status_code: int
