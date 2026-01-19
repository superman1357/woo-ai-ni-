from infrastructure.models.inventory.unit_model import UnitModel

class UnitRepository:
    def __init__(self, session_factory):
        # Dùng session_factory để mỗi lần gọi hàm là một phiên làm việc mới, tránh lỗi treo DB
        self.session_factory = session_factory

    def add(self, product_id, name, rate, is_base):
        with self.session_factory() as session:
            db_unit = UnitModel(
                product_id=product_id, 
                unit_name=name, 
                conversion_rate=rate, 
                is_base_unit=is_base
            )
            session.add(db_unit)
            session.commit()
            session.refresh(db_unit)
            return db_unit

    def get_by_product(self, product_id):
        with self.session_factory() as session:
            # Sửa lại: Chỉ lấy những đơn vị của sản phẩm đó và CHƯA bị xóa (is_deleted=False)
            return session.query(UnitModel).filter_by(
                product_id=product_id, 
                is_deleted=False
            ).all()

    def delete(self, unit_id):
        """Xóa đơn vị tính (Chuyển sang Xóa mềm)"""
        with self.session_factory() as session:
            try:
                unit = session.query(UnitModel).filter_by(unit_id=unit_id).first()
                if unit:
                    # Thay vì session.delete(unit), ta chỉ đánh dấu is_deleted = True
                    unit.is_deleted = True 
                    session.commit()
                    return True
                return False
            except Exception as e:
                session.rollback()
                raise e