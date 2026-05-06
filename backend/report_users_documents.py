from sqlalchemy import func

from app.database import SessionLocal
from app.models import Document, User


def report_user_document_counts() -> None:
    db = SessionLocal()
    try:
        rows = (
            db.query(
                User.username_email,
                User.full_name,
                func.count(Document.id).label("document_count"),
            )
            .outerjoin(Document, Document.user_id == User.user_id)
            .group_by(User.user_id)
            .order_by(func.count(Document.id).desc())
            .all()
        )

        print("Danh sach user va so luong tai lieu:")
        for username_email, full_name, count in rows:
            display_name = full_name or "(no name)"
            print(f"- {display_name} | {username_email} | documents={count}")
    finally:
        db.close()


if __name__ == "__main__":
    report_user_document_counts()
