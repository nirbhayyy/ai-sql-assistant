from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from mcp_server.database import engine
from mcp_server.sql_validator  import validate_sql
import time

from datetime import datetime, date,time as datetime_time
from decimal import Decimal
from uuid import UUID
def execute_sql(sql:str,schema:dict)->dict:
    status,message=validate_sql(sql,schema)

    if not status :
        return {
            'success':False,
            'error':message
        }

    start_time=time.perf_counter()

    try:
        with engine.connect() as conn:
            with conn.begin():

                conn.execute(text("SET TRANSACTION READ ONLY"))

                conn.execute(text("SET LOCAL statement_timeout = '5000ms'"))

                conn.execute(text("SET LOCAL search_path = pg_catalog, public"))

                result=conn.execution_options(
                    stream_results=True
                ).exec_driver_sql(sql)

                cols=list(result.keys())
                rows=result.fetchmany(101)
                truncated=len(rows)>100

                data=[
                    {
                        key:serialize_value(value)
                        for key,value in row._mapping.items()
                    }
                    for row in rows[:100]
                ]

                result.close()
                conn.rollback()

        return{
            "success": True,
            "columns": cols,
            "data": data,
            "row_count": len(data),
            "truncated": truncated,
            "execution_time": round(
                time.perf_counter() - start_time, 4
            )
        
        }
    except SQLAlchemyError:
        return {
            'success':False,
            'error':'Database query execution failed'
        }


def serialize_value(value):
    if isinstance(value,(datetime,date,datetime_time)):
        return value.isoformat()

    if isinstance(value, UUID):
        return str(value)

    if isinstance(value, dict):
        return {
            key: serialize_value(val)
            for key, val in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [serialize_value(val) for val in value]

    if isinstance(value, Decimal):
        return str(value)

    return value
    
