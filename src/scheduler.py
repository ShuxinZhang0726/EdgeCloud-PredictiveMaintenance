def schedule(risk):
    return ['cloud' if r>0.5 else 'edge' for r in risk]
