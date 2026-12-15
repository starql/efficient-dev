def format_price(cents):
    """将整数分显示为元，保留两位小数。"""
    if cents < 0:
        raise ValueError("暂不支持退款金额")
    yuan, remainder = divmod(cents, 100)
    return f"{yuan}.{remainder:02d}"
