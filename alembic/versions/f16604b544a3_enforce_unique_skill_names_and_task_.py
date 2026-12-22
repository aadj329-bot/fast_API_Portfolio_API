"""enforce unique skill names and task titles

Revision ID: f16604b544a3
Revises: 1aed403b3e8b
Create Date: 2026-12-22 10:04:17.846269

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f16604b544a3'
down_revision: Union[str, Sequence[str], None] = '1aed403b3e8b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """
    Enforce unique skill names and task titles.
    """

    # Add unique constraint to skill names
    with op.batch_alter_table("skill") as batch_op:
        batch_op.create_unique_constraint(
            "uq_skill_name",
            ["name"]
        )

    # Replace task title index with a unique index
    op.drop_index("ix_tasks_title", table_name="tasks")

    op.create_index("ix_tasks_title", "tasks", ["title"], unique=True)


def downgrade() -> None:
    """Remove uniqueness restrictions.
    """

    # Restore original task title index
    op.drop_index("ix_tasks_title", table_name="tasks")

    # Restore the original non-unique task title index
    op.create_index("ix_tasks_title", "tasks", ["title"], unique=False) 

    # Remove skill name constraint
    with op.batch_alter_table("skill") as batch_op:
        batch_op.drop_constraint("uq_skill_name", type="unique")
