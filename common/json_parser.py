from jsonpath_ng import parse

##封装JsonPath
#data表示resp.json()；expr表示JsonPath表达式
def extract(data, expr, default=None):
    matches = parse(expr).find(data)
    return matches[0].value if matches else default