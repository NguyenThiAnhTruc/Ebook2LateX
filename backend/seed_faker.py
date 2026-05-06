import random
import uuid

from faker import Faker

from app.database import SessionLocal
from app.models import Document, FormulaEntry, User


fake = Faker()

FORMULAS = [
    r"\\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}",
    r"e^{i\\pi} + 1 = 0",
    r"\\int_0^1 x^2 \\, dx = \\frac{1}{3}",
    r"\\sum_{k=1}^{n} k = \\frac{n(n+1)}{2}",
    r"\\lim_{x \\to 0} \\frac{\\sin x}{x} = 1",
    r"\\nabla \\cdot \\vec{E} = \\frac{\\rho}{\\varepsilon_0}",
]


def seed_bulk_users(total_users: int = 50) -> None:
    db = SessionLocal()
    try:
        for _ in range(total_users):
            user = User(
                user_id=uuid.uuid4(),
                username_email=fake.unique.email(),
                password_hash="hashed_password_here",
                full_name=fake.name(),
                role=random.choice(["Viewer", "Editor", "Admin"]),
            )
            db.add(user)
            db.flush()

            total_docs = random.randint(2, 5)
            for doc_idx in range(1, total_docs + 1):
                document = Document(
                    id=uuid.uuid4(),
                    user_id=user.user_id,
                    file_name=f"sample_{doc_idx}_{fake.word()}.pdf",
                    file_path_url=f"/uploads/{fake.uuid4()}.pdf",
                    status=random.choice(["Pending", "Processed", "Error"]),
                    version=1,
                )
                db.add(document)
                db.flush()

                for formula_idx in range(1, random.randint(1, 4) + 1):
                    db.add(
                        FormulaEntry(
                            id=uuid.uuid4(),
                            document_id=document.id,
                            latex_content=random.choice(FORMULAS),
                            order_index=formula_idx,
                        )
                    )

        db.commit()
        print("Da tao du lieu Faker thanh cong.")
    except Exception as exc:
        db.rollback()
        print(f"Co loi khi seed Faker: {exc}")
    finally:
        db.close()


if __name__ == "__main__":
    seed_bulk_users(50)
