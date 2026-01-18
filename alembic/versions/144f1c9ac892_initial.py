"""initial

Revision ID: 144f1c9ac892
Revises: 959276d1c89a
Create Date: 2026-01-17 18:34:21.472699

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '144f1c9ac892'
down_revision: Union[str, Sequence[str], None] = '959276d1c89a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
