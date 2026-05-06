import json
import uuid
from pathlib import Path

from app.database import SessionLocal
from app.models import Document, FormulaEntry, User


def seed_from_json(json_path: Path) -> None:
    db = SessionLocal()
    try:
        formulas = json.loads(json_path.read_text(encoding="utf-8"))

        user = User(
            user_id=uuid.uuid4(),
            username_email="json.seed@ebook2latex.local",
            password_hash="hashed_password_here",
            full_name="Json Seeder",
            role="Editor",
        )
        db.add(user)
        db.flush()

        document = Document(
            id=uuid.uuid4(),
            user_id=user.user_id,
            file_name="json_formulas.pdf",
            file_path_url="/uploads/json_formulas.pdf",
            status="Completed",
            version=1,
        )
        db.add(document)
        db.flush()

        for index, latex in enumerate(formulas, start=1):
            db.add(
                FormulaEntry(
                    id=uuid.uuid4(),
                    document_id=document.id,
                    latex_content=latex,
                    order_index=index,
                )
            )

        db.commit()
        print(f"Da nap {len(formulas)} cong thuc tu JSON.")
    except Exception as exc:
        db.rollback()
        print(f"Co loi khi seed JSON: {exc}")
    finally:
        db.close()


if __name__ == "__main__":
    seed_from_json(Path(__file__).with_name("data.json"))
