"""
Representação visual do poço, usando texto (ASCII/emoji).
"""

def get_well_visual(depth, max_depth):
    total = 30 # tamanho visual do poço

    # Calcula preenchimento
    filled = int(depth / max_depth * total)
    empty = total - filled

    # Monta coluna
    column = ["🟫"] * filled + ["⬜"] * empty

    # Adicions broca
    if filled > 0:
        column[filled - 1] = "🔻"
    
    # Retorna formato vertical
    return "\n".join(column)    