from sqlalchemy import Integer, String, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from app.models.timestamp_mixin import TimestampMixin

class AuditLog(Base, TimestampMixin):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    
    # The user who performed the action
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)
    
    # The type of action: 'CREATE', 'UPDATE', or 'DELETE'
    action: Mapped[str] = mapped_column(String, nullable=False)
    
    # The table/resource name being changed (e.g., 'patient')
    target_type: Mapped[str] = mapped_column(String, nullable=False)
    
    # The specific ID of the patient/resource changed
    target_id: Mapped[int] = mapped_column(Integer, nullable=False)
    
    # Optional: Store changes in JSON format
    changes: Mapped[dict] = mapped_column(JSON, nullable=True)

    # Relationship back to the User model
    performer: Mapped["User"] = relationship("User", back_populates="audit_logs")