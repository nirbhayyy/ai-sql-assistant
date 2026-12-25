from django.db.backends.base import schema
from sqlalchemy import inspect
from RAG.database_connection import EXCLUDED_TABLES

def build_sql_document(engine)->list[dict]:
    inspector=inspect(engine)

    tables=inspector.get_table_names(
        schema='public'
    )

    allow_tables={
        tab for tab in tables
        if tab not in EXCLUDED_TABLES
    }

    documets=[]

    for table in sorted(allow_tables):
        colunms=inspector.get_columns(table,schema='public')

        pk=inspector.get_pk_constraint(table, schema='public')
        primary_key=pk.get('constrained_columns') or []

        foregin_keu=inspector.get_foreign_keys(table,schema='public')

        lines = [
            f"Table: {table}",
            "",
            "Columns:"
        ]

        for col in colunms:
            column_name=col['name']
            data_type=col['type']

            line = f"- {column_name}: {data_type}"

            if column_name in pk:
                line+=' (Primary Key)'

            if not col['nullable']:
                line+=" (NOT NULL)"

            lines.append(line)
        lines.append("")
        lines.append('realtionship')

        for fk in foregin_keu:
            target_table=fk['referred_table']
            target_schema=fk.get('referred_schema')

            if target_schema not in (None,'public'):
                continue

            if target_table not in allow_tables:
                continue

            for source,target in zip(
                fk['constrained_columns'],
                fk['referred_columns']):

                lines.append(f"- {table}.{source} -> "
                    f"{target_table}.{target}")
        documets.append({
           "id": f"public.{table}",
            "table_name": table,
            "content": "\n".join(lines) 
        })

    return documets



