import sqlglot
from sqlglot import exp
from sqlglot.errors import SqlglotError
from sqlalchemy import inspect
from sqlglot.optimizer.qualify import qualify
from sqlglot.errors import OptimizeError,SqlglotError


ALLOWED_FUNCTIONS = {
    # Aggregation
    "COUNT",
    "SUM",
    "AVG",
    "MIN",
    "MAX",

    # Mathematical
    "ROUND",
    "ABS",
    "CEIL",
    "FLOOR",

    # String
    "LOWER",
    "UPPER",
    "LENGTH",
    "TRIM",
    "CONCAT",
    "SUBSTRING",

    # Date and time
    "DATE_TRUNC",
    "TIMESTAMP_TRUNC",
    "EXTRACT",
    "CURRENT_DATE",
    "CURRENT_TIMESTAMP",

    # Null handling
    "COALESCE",
    "NULLIF",

    # Conversion and conditional
    "CAST",
    "CASE",
    "IF",

    # Window functions
    "ROW_NUMBER",
    "RANK",
    "DENSE_RANK",
    "LAG",
    "LEAD"
}


def is_sql_safe(sql:str)->tuple[bool,str]:
    if not sql or not sql.strip():
        return False,'SQL is empty'

    try:

        statment=sqlglot.parse(sql,read='postgres')
    except SqlglotError :
        return False,'Invalid SQL syntax'

    if len(statment)!=1:
        return False,'Only one SQL Statment is Allowed'

    parse=statment[0]

    if not isinstance(parse,exp.Select):
        return False,"Only SELECT queries are allowed"

    blocked_expressions = (
        exp.Insert,
        exp.Update,
        exp.Delete,
        exp.Drop,
        exp.Alter,
        exp.Create,
        exp.Command,
        exp.Into,
        exp.Lock
    )

    for node in parse.walk():
        if isinstance(node,blocked_expressions):
            return False,(
                f'Blocked SQL opertion : '
                f'{type(node).__name__}'
            )
    return True,'SQL struuctre is Valid'



def extract_table(sql:str)->list[dict]:
    parsed=sqlglot.parse_one(sql,read='postgres')

    tables=[]

    for table in parsed.find_all(exp.Table):
        tables.append({
            "table_name": table.name,
            "alias": table.alias,
            "schema": table.db or "public",
            "catalog": table.catalog
        })

    return tables


def extract_columns(sql:str)->list[dict]:
    parsed=sqlglot.parse_one(sql,read='postgres')

    colunms=[]

    for col in parsed.find_all(exp.Column):
        colunms.append({
            'table':col.table or None,
            'colunm':col.name
        })

    return colunms


def build_validation_schema(engine,allow_table:set[str])->dict:
    inspector=inspect(engine)   
    schema={'public':{}}

    for table in sorted(allow_table):
        columns=inspector.get_columns(table,schema='public')

        schema['public'][table]={
            column['name']:str(column['type'])
            for column in columns
        }

    return schema



def validate_table(
    sql: str,
    allowed_tables: set[str]
) -> tuple[bool, str]:

    status, message = is_sql_safe(sql)

    if not status:
        return False, message

    try:
        parsed = sqlglot.parse_one(
            sql,
            read="postgres"
        )

        # Normalize unquoted PostgreSQL identifiers
        for identifier in parsed.find_all(exp.Identifier):

            if not identifier.args.get("quoted"):
                identifier.set(
                    "this",
                    identifier.name.lower()
                )

        # Restrict CTEs for now
        if parsed.find(exp.CTE):
            return False, "CTEs are not supported yet"

        tables = list(parsed.find_all(exp.Table))

        if not tables:
            return False, "No database table found"

        for table in tables:

            if not isinstance(table.this, exp.Identifier):
                return False, "Unsupported table expression"

            table_name = table.name
            schema_name = table.db or "public"

            if table.catalog:
                return False, "Catalog references are not allowed"

            if schema_name != "public":
                return False, f"Unauthorized schema: {schema_name}"

            if table_name not in allowed_tables:
                return False, f"Unauthorized table: {table_name}"

        return True, "All tables are authorized"

    except SqlglotError:
        return False, "Invalid SQL syntax"



    
def validate_columns(sql:str,scema:dict)->tuple[bool,str]:
    status,message=validate_table(sql,set(scema.get('public',{}).keys()))


    if not status:
        return False,message

    try:
        parsed=sqlglot.parse_one(sql,read='postgres')

        qualify(
            parsed,
            dialect='postgres',
            db='public',
            schema=scema,
            validate_qualify_columns=True,
            
            expand_stars=True
        )

        return True,'All colunms are Valid'

    except OptimizeError as e:
        return False,f'Column validation failed: {e}'

    except SqlglotError:
         return False, "SQL validation failed"


def validate_function(sql:str)->tuple[bool,str]:
    status,message =is_sql_safe(sql)

    if not status:
        return False, message

    try:
        parsed=sqlglot.parse_one(sql,read='postgres')

        for function in parsed.find_all(exp.Func):
            if isinstance(function,exp.Anonymous):
                function_name=function.name.upper()

            else:
                function_name=function.sql_name().upper()


            if function_name not in ALLOWED_FUNCTIONS:
                return False,(
                    f"Unauthorized function: {function_name}"
                )

        return True, "All functions are authorized"
    except SqlglotError:
        return False,"SQL function validation failed"


def validate_sql(sql:str,schema:dict)->tuple[bool,str]:
    status,message=validate_function(sql)

    if not status:
        return False ,message

    status,message = validate_columns(sql,schema)

    if not status:
        return False,message

    return True ,'All sql Validation passed'

