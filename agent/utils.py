import json

def parse_mcp_response(context)->dict:
    if isinstance(context,dict):
        return context

    if isinstance(context,str):
        try:
            result=json.loads(context)

            if isinstance(result,dict):
                return result

        except json.JSONDecodeError:
            pass

    if isinstance(context,list):
        for item in context:
            if isinstance(item,dict) and item.get('type')=='text':
                try:
                    result=json.loads(item.get('text',''))
                    if isinstance(result,dict):
                        return result
                except json.JSONDecodeError:
                    continue


    return {
        'success':False,
        'error':'Unable to parse MCP response'
    }
