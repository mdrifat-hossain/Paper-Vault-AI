"""fix timestamp columns

Revision ID: 0f5ebab0f397
Revises:
Create Date: 2026-12-26 05:03:48.048697

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "0f5ebab0f397"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Rename existing column instead of deleting it
    op.alter_column(
        "paperlist",
        "Update_at",
        new_column_name="updated_at",
        existing_type=sa.DateTime(),
        existing_nullable=False,
        server_default=sa.text("now()"),
    )

    # Set automatic default for created_at
    op.alter_column(
        "paperlist",
        "created_at",
        existing_type=sa.DateTime(),
        existing_nullable=False,
        server_default=sa.text("now()"),
    )


def downgrade() -> None:
    # Remove the created_at default
    op.alter_column(
        "paperlist",
        "created_at",
        existing_type=sa.DateTime(),
        existing_nullable=False,
        server_default=None,
    )

    # Restore the original column name
    op.alter_column(
        "paperlist",
        "updated_at",
        new_column_name="Update_at",
        existing_type=sa.DateTime(),
        existing_nullable=False,
        server_default=None,
    )
