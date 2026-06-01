from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Recolector(BaseModel):
    nombre: str
    kilos_diarios: list[int]

@app.post("/liquidar-pago")
def liquidar_pago(recolector: Recolector):

    total_kilos = 0

    for kilo in recolector.kilos_diarios:
        total_kilos += kilo

    pago_base = total_kilos * 600

    if total_kilos > 150:
        bono = 50000
    elif total_kilos > 100:
        bono = 20000
    else:
        bono = 0

    pago_neto = pago_base + bono

    return {
        "nombre": recolector.nombre,
        "total_kilos": total_kilos,
        "pago_base": pago_base,
        "bono": bono,
        "pago_neto": pago_neto
    }