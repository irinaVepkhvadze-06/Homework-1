from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = 'cfb474d86921'
down_revision: Union[str, Sequence[str], None] = '2298ea4a1a37'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_table(
        'readers',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('full_name', sa.String(length=150), nullable=False),
        sa.Column('email', sa.String(length=150), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email')
    )
    op.add_column('books', sa.Column('page_count', sa.Integer(), nullable=True))
    op.add_column('books', sa.Column('isbn', sa.String(length=20), nullable=True))
    op.create_unique_constraint('uq_books_isbn', 'books', ['isbn'])

def downgrade() -> None:
    op.drop_constraint('uq_books_isbn', 'books', type_='unique')
    op.drop_column('books', 'isbn')
    op.drop_column('books', 'page_count')
    op.drop_table('readers')
