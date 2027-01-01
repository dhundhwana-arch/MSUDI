"""Canonical 20-Module + SUB-AI-01 Schema Registry (COR-05 / AUD-FND-006).

Maps each module to its authoritative PostgreSQL schema name and its deterministic
SQLite prototype table prefix (`<schema>__<table>`).
"""

from __future__ import annotations

CANONICAL_SCHEMA_REGISTRY: dict[str, tuple[str, ...]] = {
    "MOD-01": ("iam",),
    "MOD-02": ("admissions",),
    "MOD-03": ("academic",),
    "MOD-04": ("exam",),
    "MOD-05": ("finance",),
    "MOD-06": ("attendance",),
    "MOD-07": ("faculty",),
    "MOD-08": ("org",),
    "MOD-09": ("welfare",),
    "MOD-10": ("campus",),
    "MOD-11": ("library",),
    "MOD-12": ("helpdesk",),
    "MOD-13": ("notifications",),
    "MOD-14": ("events",),
    "MOD-15": ("research",),
    "MOD-16": ("alumni_placement",),
    "MOD-17": ("governance",),
    "MOD-18": ("analytics",),
    "MOD-19": ("security", "audit"),
    "MOD-20": ("integration",),
    "SUB-AI-01": ("ai_rag",),
}

ALL_CANONICAL_SCHEMAS: frozenset[str] = frozenset(
    schema for schemas in CANONICAL_SCHEMA_REGISTRY.values() for schema in schemas
)


def physical_table_name(schema: str, table: str, *, dialect: str = "sqlite") -> str:
    """Return physical table identifier for SQLite (`schema__table`) or PostgreSQL (`schema.table`)."""
    if schema not in ALL_CANONICAL_SCHEMAS:
        raise ValueError(f"Unregistered logical schema '{schema}'.")
    if dialect == "sqlite":
        return f"{schema}__{table}"
    if dialect == "postgresql":
        return f"{schema}.{table}"
    raise ValueError(f"Unsupported database dialect '{dialect}'.")
