"""Pydantic schemas for API validation and serialization."""
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models import BillingPeriod, SubscriptionStatus


class CategoryBase(BaseModel):
    """Shared category fields."""

    name: str = Field(min_length=1, max_length=80)
    color: str = Field(default="#64748b", min_length=4, max_length=20)


class CategoryCreate(CategoryBase):
    """Payload for category creation."""

    is_default: bool = False


class CategoryUpdate(BaseModel):
    """Payload for category updates."""

    name: str | None = Field(default=None, min_length=1, max_length=80)
    color: str | None = Field(default=None, min_length=4, max_length=20)
    is_default: bool | None = None


class CategoryRead(CategoryBase):
    """Category returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    is_default: bool
    created_at: datetime
    updated_at: datetime


class SubscriptionBase(BaseModel):
    """Shared subscription fields."""

    title: str = Field(min_length=1, max_length=160)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    currency: str = Field(default="RUB", min_length=3, max_length=3)
    billing_period: BillingPeriod = BillingPeriod.MONTHLY
    next_payment_date: date
    status: SubscriptionStatus = SubscriptionStatus.ACTIVE
    description: str | None = None
    category_id: int


class SubscriptionCreate(SubscriptionBase):
    """Payload for subscription creation."""


class SubscriptionUpdate(BaseModel):
    """Payload for subscription updates."""

    title: str | None = Field(default=None, min_length=1, max_length=160)
    price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    currency: str | None = Field(default=None, min_length=3, max_length=3)
    billing_period: BillingPeriod | None = None
    next_payment_date: date | None = None
    status: SubscriptionStatus | None = None
    description: str | None = None
    category_id: int | None = None


class SubscriptionRead(SubscriptionBase):
    """Subscription returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
    category: CategoryRead
