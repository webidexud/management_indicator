from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Numeric, Enum as SAEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.db.database import Base


class TipoMedicion(str, enum.Enum):
    porcentaje = "porcentaje"
    numero = "numero"
    texto = "texto"


class EstadoSemaforo(str, enum.Enum):
    verde = "verde"
    amarillo = "amarillo"
    rojo = "rojo"
    sin_dato = "sin_dato"


class Area(Base):
    __tablename__ = "areas"
    id = Column(Integer, primary_key=True)
    nombre = Column(String(200), nullable=False)
    color_hex = Column(String(7), nullable=False, default="#185FA5")
    orden = Column(Integer, default=0)
    indicadores = relationship("Indicador", back_populates="area", cascade="all, delete-orphan")


class Indicador(Base):
    __tablename__ = "indicadores"
    id = Column(Integer, primary_key=True)
    area_id = Column(Integer, ForeignKey("areas.id"), nullable=False)
    nombre = Column(String(300), nullable=False)
    descripcion = Column(Text, nullable=False)
    meta = Column(String(300), nullable=False)
    frecuencia = Column(String(100), nullable=False)
    tipo_medicion = Column(SAEnum(TipoMedicion), nullable=False, default=TipoMedicion.porcentaje)
    orden = Column(Integer, default=0)
    area = relationship("Area", back_populates="indicadores")
    registros = relationship("RegistroIndicador", back_populates="indicador", cascade="all, delete-orphan", order_by="RegistroIndicador.fecha_registro.desc()")


class RegistroIndicador(Base):
    __tablename__ = "registros_indicador"
    id = Column(Integer, primary_key=True)
    indicador_id = Column(Integer, ForeignKey("indicadores.id"), nullable=False)
    fecha_registro = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    valor_numerico = Column(Numeric(10, 2), nullable=True)
    valor_texto = Column(Text, nullable=True)
    comentario = Column(Text, nullable=True)
    semaforo = Column(SAEnum(EstadoSemaforo), nullable=False, default=EstadoSemaforo.sin_dato)
    archivo_nombre = Column(String(300), nullable=True)
    archivo_path = Column(String(500), nullable=True)
    indicador = relationship("Indicador", back_populates="registros")
