from flask import Blueprint, request, jsonify
from api.middlewares.auth_middleware import token_required
from dependency_injector.wiring import inject, Provide
from dependency_container import Container

# Khởi tạo Blueprint
unit_bp = Blueprint('unit_bp', __name__)

@unit_bp.route('/', methods=['POST'])
@token_required
@inject
def create_new_unit(current_user, unit_service = Provide[Container.unit_service]):
    """
    Tạo đơn vị tính mới cho sản phẩm (Thùng, Lon, Cái...)
    ---
    tags: [Inventory - Unit]
    security: [{BearerAuth: []}]
    parameters:
      - in: body
        name: body
        schema:
          required: [unit_name, product_id]
          properties:
            unit_name: {type: string, example: "Thùng"}
            product_id: {type: integer, example: 1}
            conversion_rate: {type: number, example: 24}
            is_base_unit: {type: boolean, default: true}
    responses:
      201:
        description: Tạo thành công
      400:
        description: Dữ liệu không hợp lệ
    """
    try:
        data = request.get_json()
        # Gọi hàm add_new_unit đã thống nhất ở lớp Service
        result = unit_service.add_new_unit(data)
        return jsonify({
            "message": "Thêm đơn vị tính thành công",
            "unit_id": result.unit_id
        }), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Lỗi hệ thống khi tạo đơn vị tính"}), 500

@unit_bp.route('/product/<int:product_id>', methods=['GET'])
@token_required
@inject
def list_units(product_id, current_user, unit_service = Provide[Container.unit_service]):
    """
    Lấy danh sách đơn vị tính của một sản phẩm
    ---
    tags: [Inventory - Unit]
    security: [{BearerAuth: []}]
    parameters:
      - name: product_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Danh sách đơn vị tính
    """
    try:
        # Gọi hàm list_units_by_product đã thống nhất ở lớp Service
        units = unit_service.list_units_by_product(product_id)
        return jsonify([{
            "id": u.unit_id, 
            "name": u.unit_name,
            "rate": float(u.conversion_rate) if u.conversion_rate else 1.0,
            "is_base": u.is_base_unit
        } for u in units]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@unit_bp.route('/<int:unit_id>', methods=['DELETE'])
@token_required
@inject
def delete_unit(unit_id, current_user, unit_service = Provide[Container.unit_service]):
    """
    Xóa đơn vị tính (Xóa mềm)
    ---
    tags: [Inventory - Unit]
    security: [{BearerAuth: []}]
    """
    try:
        # Gọi hàm remove_unit đã thống nhất ở lớp Service
        success = unit_service.remove_unit(unit_id)
        if success:
            return jsonify({"message": "Đã xóa đơn vị tính thành công"}), 200
        return jsonify({"message": "Không tìm thấy đơn vị tính để xóa"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400