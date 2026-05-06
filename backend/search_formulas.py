from app.database import SessionLocal
from app.models import FormulaEntry


def find_formulas_by_keyword(keyword: str) -> list[FormulaEntry]:
    db = SessionLocal()
    try:
        return (
            db.query(FormulaEntry)
            .filter(FormulaEntry.latex_content.ilike(f"%{keyword}%"))
            .order_by(FormulaEntry.created_at.desc())
            .all()
        )
    finally:
        db.close()


def main() -> None:
    keyword = input("Nhap tu khoa can tim (vd: sqrt): ").strip()
    results = find_formulas_by_keyword(keyword)

    print(f"Tim thay {len(results)} cong thuc chua '{keyword}':")
    for item in results:
        print(f"- id={item.id} | order={item.order_index} | latex={item.latex_content}")


if __name__ == "__main__":
    main()
