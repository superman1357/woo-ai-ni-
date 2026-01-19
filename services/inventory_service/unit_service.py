class UnitService:
    def __init__(self, repo):
        # Repository sẽ được hệ thống tự động truyền vào đây qua Container
        self.repo = repo

    def add_new_unit(self, data):
        """Xử lý logic và thêm đơn vị tính mới"""
        product_id = data.get('product_id')
        name = data.get('unit_name')
        # Nếu người dùng không gửi rate, mặc định là 1.0
        rate = data.get('conversion_rate', 1.0)
        # Nếu không gửi is_base_unit, mặc định là True
        is_base = data.get('is_base_unit', True)

        # 1. Kiểm tra logic bắt buộc
        if not product_id:
            raise ValueError("product_id là bắt buộc")
        if not name:
            raise ValueError("Tên đơn vị không được để trống")

        # 2. Gọi xuống hàm add của Repository với đúng các tham số
        return self.repo.add(
            product_id=product_id, 
            name=name, 
            rate=rate, 
            is_base=is_base
        )

    def list_units_by_product(self, product_id):
        """Lấy danh sách đơn vị tính của một sản phẩm cụ thể"""
        if not product_id:
            return []
        return self.repo.get_by_product(product_id)

    def remove_unit(self, unit_id):
        """Thực hiện xóa đơn vị tính (gọi hàm xóa mềm ở repo)"""
        if not unit_id:
            return False
        return self.repo.delete(unit_id)