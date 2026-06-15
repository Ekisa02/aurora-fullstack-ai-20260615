from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from ai_app.data.db import get_db

DBSessionDep = Annotated[Session, Depends(get_db)]
