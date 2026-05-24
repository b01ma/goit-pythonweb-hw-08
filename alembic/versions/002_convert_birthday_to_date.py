"""Convert birthday column to date.

Revision ID: 002
Revises: 001
Create Date: 2026-05-24 12:00:00.000000
"""

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "002"
down_revision = "001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Upgrade database schema."""
    op.alter_column(
        "contacts",
        "birthday",
        existing_type=sa.String(length=10),
        type_=sa.Date(),
        postgresql_using="birthday::date",
        existing_nullable=False,
    )


def downgrade() -> None:
    """Downgrade database schema."""
    op.alter_column(
        "contacts",
        "birthday",
        existing_type=sa.Date(),
        type_=sa.String(length=10),
        postgresql_using="birthday::text",
        existing_nullable=False,
    )