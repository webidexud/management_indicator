from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from decimal import Decimal
from app.models.models import TipoMedicion, EstadoSemaforo


class AreaBase(BaseModel):
    nombre: str
    color_hex: str
    orden: int = 0

class AreaOut(AreaBase):
    id: int
    model_config = {"from_attributes": True}


class IndicadorBase(BaseModel):
    nombre: str
    descripcion: str
    meta: str
    frecuencia: str
    tipo_medicion: TipoMedicion
    orden: int = 0

class IndicadorOut(IndicadorBase):
    id: int
    area_id: int
    area: AreaOut
    model_config = {"from_attributes": True}

class IndicadorConRegistros(IndicadorOut):
    registros: List["RegistroOut"] = []


class RegistroCreate(BaseModel):
    valor_numerico: Optional[Decimal] = None
    valor_texto: Optional[str] = None
    comentario: Optional[str] = None
    semaforo: EstadoSemaforo = EstadoSemaforo.sin_dato

class RegistroOut(BaseModel):
    id: int
    indicador_id: int
    fecha_registro: datetime
    valor_numerico: Optional[Decimal] = None
    valor_texto: Optional[str] = None
    comentario: Optional[str] = None
    semaforo: EstadoSemaforo
    archivo_nombre: Optional[str] = None
    archivo_path: Optional[str] = None
    model_config = {"from_attributes": True}


IndicadorConRegistros.model_rebuild()
