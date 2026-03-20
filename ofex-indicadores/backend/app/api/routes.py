from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from decimal import Decimal
import os, uuid, aiofiles

from app.db.database import get_db
from app.models.models import Area, Indicador, RegistroIndicador, EstadoSemaforo, TipoMedicion
from app.schemas.schemas import AreaOut, IndicadorOut, IndicadorConRegistros, RegistroOut

router = APIRouter()
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "/uploads")


# ── Áreas ──────────────────────────────────────────────────────────────────

@router.get("/areas", response_model=List[AreaOut])
def get_areas(db: Session = Depends(get_db)):
    return db.query(Area).order_by(Area.orden).all()


# ── Indicadores ────────────────────────────────────────────────────────────

@router.get("/areas/{area_id}/indicadores", response_model=List[IndicadorOut])
def get_indicadores_por_area(area_id: int, db: Session = Depends(get_db)):
    area = db.query(Area).filter(Area.id == area_id).first()
    if not area:
        raise HTTPException(404, "Área no encontrada")
    return db.query(Indicador).filter(Indicador.area_id == area_id).order_by(Indicador.orden).all()


@router.get("/indicadores/{indicador_id}", response_model=IndicadorConRegistros)
def get_indicador(indicador_id: int, db: Session = Depends(get_db)):
    ind = (db.query(Indicador)
           .options(joinedload(Indicador.registros), joinedload(Indicador.area))
           .filter(Indicador.id == indicador_id).first())
    if not ind:
        raise HTTPException(404, "Indicador no encontrado")
    return ind


# ── Registros ──────────────────────────────────────────────────────────────

@router.post("/indicadores/{indicador_id}/registros", response_model=RegistroOut)
async def crear_registro(
    indicador_id: int,
    valor_numerico: Optional[str] = Form(None),
    valor_texto: Optional[str] = Form(None),
    comentario: Optional[str] = Form(None),
    semaforo: str = Form("sin_dato"),
    archivo: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    ind = db.query(Indicador).filter(Indicador.id == indicador_id).first()
    if not ind:
        raise HTTPException(404, "Indicador no encontrado")

    archivo_nombre = None
    archivo_path = None

    if archivo and archivo.filename:
        ext = os.path.splitext(archivo.filename)[1]
        safe_name = f"{uuid.uuid4().hex}{ext}"
        dest = os.path.join(UPLOAD_DIR, safe_name)
        os.makedirs(UPLOAD_DIR, exist_ok=True)
        async with aiofiles.open(dest, "wb") as f:
            content = await archivo.read()
            await f.write(content)
        archivo_nombre = archivo.filename
        archivo_path = safe_name

    val_num = Decimal(valor_numerico) if valor_numerico and valor_numerico.strip() else None

    registro = RegistroIndicador(
        indicador_id=indicador_id,
        valor_numerico=val_num,
        valor_texto=valor_texto or None,
        comentario=comentario or None,
        semaforo=EstadoSemaforo(semaforo),
        archivo_nombre=archivo_nombre,
        archivo_path=archivo_path,
    )
    db.add(registro)
    db.commit()
    db.refresh(registro)
    return registro


@router.delete("/registros/{registro_id}", status_code=204)
def eliminar_registro(registro_id: int, db: Session = Depends(get_db)):
    reg = db.query(RegistroIndicador).filter(RegistroIndicador.id == registro_id).first()
    if not reg:
        raise HTTPException(404, "Registro no encontrado")
    if reg.archivo_path:
        path = os.path.join(UPLOAD_DIR, reg.archivo_path)
        if os.path.exists(path):
            os.remove(path)
    db.delete(reg)
    db.commit()


@router.get("/uploads/{filename}")
def descargar_archivo(filename: str):
    path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(path):
        raise HTTPException(404, "Archivo no encontrado")
    return FileResponse(path)
