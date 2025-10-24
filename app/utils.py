# app/utils.py
def format_currency(value: float) -> str:
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def get_stock_alert(count: int) -> tuple:
    if count == 0:
        return "Estoque adequado", "success"
    elif count <= 5:
        return f"Atenção: {count} item com estoque baixo", "warning"
    else:
        return f"Urgente: {count} itens com estoque crítico", "error"