"""Database operations for categories and subscriptions."""
from collections.abc import Sequence

from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session

from app.models import Category, Subscription, SubscriptionStatus
from app.schemas import (
    CategoryCreate,
    CategoryUpdate,
    SubscriptionCreate,
    SubscriptionUpdate,
)


DEFAULT_CATEGORIES = [
    ("Стриминг", "#ef4444"),
    ("Музыка", "#8b5cf6"),
    ("Облако", "#0ea5e9"),
    ("VPN", "#14b8a6"),
    ("AI", "#f97316"),
    ("Игры", "#22c55e"),
    ("Другое", "#64748b"),
]


def get_category(db: Session, category_id: int) -> Category | None:
    """Return one category by ID."""
    return db.get(Category, category_id)


def get_category_by_name(db: Session, name: str) -> Category | None:
    """Return one category by exact name."""
    return db.scalar(select(Category).where(Category.name == name))


def get_categories(db: Session) -> Sequence[Category]:
    """Return all categories ordered by name."""
    return db.scalars(select(Category).order_by(Category.name)).all()


def create_category(db: Session, category_in: CategoryCreate) -> Category:
    """Create a category."""
    category = Category(**category_in.model_dump())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def update_category(db: Session, category: Category, category_in: CategoryUpdate) -> Category:
    """Update a category with provided fields."""
    for field, value in category_in.model_dump(exclude_unset=True).items():
        setattr(category, field, value)
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category: Category) -> None:
    """Delete a category and its subscriptions."""
    db.delete(category)
    db.commit()


def seed_default_categories(db: Session) -> None:
    """Create default categories when the database is empty."""
    existing_names = set(db.scalars(select(Category.name)).all())
    for name, color in DEFAULT_CATEGORIES:
        if name not in existing_names:
            db.add(Category(name=name, color=color, is_default=True))
    db.commit()


def get_subscription(db: Session, subscription_id: int) -> Subscription | None:
    """Return one subscription by ID."""
    return db.get(Subscription, subscription_id)


def get_subscriptions(
    db: Session,
    *,
    search: str | None = None,
    status: SubscriptionStatus | None = None,
    category_id: int | None = None,
    sort: str = "next_payment_date",
) -> Sequence[Subscription]:
    """Return subscriptions with optional search, filters, and sorting."""
    query: Select[tuple[Subscription]] = select(Subscription)

    if search:
        query = query.where(Subscription.title.ilike(f"%{search}%"))
    if status:
        query = query.where(Subscription.status == status)
    if category_id:
        query = query.where(Subscription.category_id == category_id)

    sort_columns = {
        "title": Subscription.title,
        "price": Subscription.price,
        "next_payment_date": Subscription.next_payment_date,
        "created_at": Subscription.created_at,
    }
    query = query.order_by(sort_columns.get(sort, Subscription.next_payment_date))
    return db.scalars(query).all()


def create_subscription(db: Session, subscription_in: SubscriptionCreate) -> Subscription:
    """Create a subscription."""
    subscription = Subscription(**subscription_in.model_dump())
    db.add(subscription)
    db.commit()
    db.refresh(subscription)
    return subscription


def update_subscription(
    db: Session,
    subscription: Subscription,
    subscription_in: SubscriptionUpdate,
) -> Subscription:
    """Update a subscription with provided fields."""
    for field, value in subscription_in.model_dump(exclude_unset=True).items():
        setattr(subscription, field, value)
    db.commit()
    db.refresh(subscription)
    return subscription


def delete_subscription(db: Session, subscription: Subscription) -> None:
    """Delete a subscription."""
    db.delete(subscription)
    db.commit()


def count_active_subscriptions(db: Session) -> int:
    """Return the number of active subscriptions."""
    return db.scalar(
        select(func.count()).select_from(Subscription).where(
            Subscription.status == SubscriptionStatus.ACTIVE,
        ),
    ) or 0
