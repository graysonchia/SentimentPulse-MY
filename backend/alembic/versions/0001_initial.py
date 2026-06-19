"""Initial SentimentPulse schema."""

from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "articles",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(500), nullable=False),
        sa.Column("source", sa.String(120), nullable=False),
        sa.Column("url", sa.String(1000), nullable=False),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("vader_score", sa.Float()),
        sa.Column("vader_label", sa.String(20)),
        sa.Column("finbert_score", sa.Float()),
        sa.Column("finbert_label", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_articles_url", "articles", ["url"], unique=True)
    op.create_index("ix_articles_source", "articles", ["source"])
    op.create_index("ix_articles_published_at", "articles", ["published_at"])
    op.create_index("ix_articles_vader_label", "articles", ["vader_label"])
    op.create_index("ix_articles_finbert_label", "articles", ["finbert_label"])
    op.create_table(
        "market_data",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("symbol", sa.String(20), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("close", sa.Float(), nullable=False),
        sa.Column("change_pct", sa.Float()),
        sa.UniqueConstraint("symbol", "date", name="uq_market_symbol_date"),
    )
    op.create_index("ix_market_data_symbol", "market_data", ["symbol"])
    op.create_index("ix_market_data_date", "market_data", ["date"])
    op.create_table(
        "correlation_snapshots",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("symbol", sa.String(20), nullable=False),
        sa.Column("sentiment_avg", sa.Float(), nullable=False),
        sa.Column("sentiment_label", sa.String(20), nullable=False),
        sa.Column("market_close", sa.Float(), nullable=False),
        sa.Column("market_change_pct", sa.Float()),
        sa.Column("correlation_score", sa.Float()),
        sa.UniqueConstraint("date", "symbol", name="uq_correlation_date_symbol"),
    )
    op.create_index("ix_correlation_snapshots_date", "correlation_snapshots", ["date"])
    op.create_index("ix_correlation_snapshots_symbol", "correlation_snapshots", ["symbol"])


def downgrade() -> None:
    op.drop_table("correlation_snapshots")
    op.drop_table("market_data")
    op.drop_table("articles")
