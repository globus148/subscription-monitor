"""Subscription API endpoints."""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.models import SubscriptionStatus
from app.schemas import SubscriptionCreate, SubscriptionRead, SubscriptionUpdate

router = APIRouter(prefix="/api/subscriptions", tags=["subscriptions"])


@router.get("", response_model=list[SubscriptionRead])
def list_subscriptions(
    search: str | None = None,
    status_filter: SubscriptionStatus | None = Query(default=None, alias="status"),
    category_id: int | None = None,
    sort: str = "next_payment_date",
    db: Session = Depends(get_db),
):
    """List subscriptions with optional filters."""
    return crud.get_subscriptions(
        db,
        search=search,
        status=status_filter,
        category_id=category_id,
        sort=sort,
    )


@router.get("/{subscription_id}", response_model=SubscriptionRead)
def get_subscription(subscription_id: int, db: Session = Depends(get_db)):
    """Get one subscription."""
    subscription = crud.get_subscription(db, subscription_id)
    if subscription is None:
        raise HTTPException(status_code=404, detail="Subscription not found")
    return subscription


@router.post("", response_model=SubscriptionRead, status_code=status.HTTP_201_CREATED)
def create_subscription(
    subscription_in: SubscriptionCreate,
    db: Session = Depends(get_db),
):
    """Create a subscription."""
    if crud.get_category(db, subscription_in.category_id) is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return crud.create_subscription(db, subscription_in)


@router.put("/{subscription_id}", response_model=SubscriptionRead)
def update_subscription(
    subscription_id: int,
    subscription_in: SubscriptionUpdate,
    db: Session = Depends(get_db),
):
    """Update a subscription."""
    subscription = crud.get_subscription(db, subscription_id)
    if subscription is None:
        raise HTTPException(status_code=404, detail="Subscription not found")
    if subscription_in.category_id and crud.get_category(db, subscription_in.category_id) is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return crud.update_subscription(db, subscription, subscription_in)


@router.delete("/{subscription_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_subscription(subscription_id: int, db: Session = Depends(get_db)):
    """Delete a subscription."""
    subscription = crud.get_subscription(db, subscription_id)
    if subscription is None:
        raise HTTPException(status_code=404, detail="Subscription not found")
    crud.delete_subscription(db, subscription)
