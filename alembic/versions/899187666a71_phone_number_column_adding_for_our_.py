"""phone number column adding for our users table

Revision ID: 899187666a71
Revises: 
Create Date: 2026-12-27 10:46:42.647666

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '899187666a71'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users',sa.Column('phone_number',sa.String(11),nullable=True)
    )

def downgrade() -> None:
    op.drop_column('users','phone_number')
