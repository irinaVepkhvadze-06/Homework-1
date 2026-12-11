from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = '98f42d65d4ff'
down_revision: Union[str, Sequence[str], None] = 'cfb474d86921'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.add_column('books', sa.Column('borrowed_by_id', sa.Integer(), nullable=True))
    op.create_foreign_key('fk_books_borrowed_by_id_readers', 'books', 'readers', ['borrowed_by_id'], ['id'])

def downgrade() -> None:
    op.drop_constraint('fk_books_borrowed_by_id_readers', 'books', type_='foreignkey')
    op.drop_column('books', 'borrowed_by_id')
