import sqlglot
from sqlglot import exp
from sqlglot.errors import SqlglotError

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