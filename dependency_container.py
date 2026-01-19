from dependency_injector import containers, providers
from infrastructure.databases import session 

# --- 1. REPOSITORIES ---
# ... (Giữ nguyên các import khác) ...
from infrastructure.repositories.inventory_repo.unit_repository import UnitRepository

# --- 2. SERVICES ---
# ... (Giữ nguyên các import khác) ...
from services.inventory_service.unit_service import UnitService

class Container(containers.DeclarativeContainer):
    
    wiring_config = containers.WiringConfiguration(modules=[
        "api.controllers.auth_controller",
        "api.controllers.access_and_identity_control.administrator_controller",
        "api.controllers.access_and_identity_control.business_owner_controller",
        "api.controllers.access_and_identity_control.employee_controller",
        "api.controllers.access_and_identity_control.subscription_plan_controller",
        "api.controllers.inventory_control.product_controller",
        "api.controllers.inventory_control.unit_controller", # ✅ Đã có
        "api.controllers.inventory_control.supplier_controller",
        "api.controllers.inventory_control.stock_import_controller",
        "api.controllers.inventory_control.stock_import_detail_controller",
        "api.controllers.inventory_control.category_controller",
        "api.controllers.inventory_control.inventory_check_controller",
        "api.controllers.sale_and_finance_control.customer_controller",
        "api.controllers.sale_and_finance_control.order_controller",
        "api.controllers.sale_and_finance_control.order_detail_controller",
        "api.controllers.sale_and_finance_control.payment_controller",
        "api.controllers.sale_and_finance_control.debt_controller",
        "api.controllers.sale_and_finance_control.return_order_controller",
        "api.controllers.sale_and_finance_control.expense_controller",
        "api.controllers.sale_and_finance_control.account_report_controller",
        "api.controllers.ai_core_control.ai_assistant_controller",
        "api.controllers.ai_core_control.ai_draft_order_controller",
    ])

    # Fix lỗi deepcopy sessions

    # --- REPOSITORIES ---
    # ... (Giữ nguyên các repo khác) ...

    # SỬA DÒNG NÀY: Để khớp với hàm __init__(self, session_factory) trong Repo
    unit_repo = providers.Factory(
        UnitRepository, 
        session_factory=db_session 
    )

    # ... (Giữ nguyên các repo khác) ...

    # --- SERVICES ---
    # ... (Giữ nguyên các service khác) ...

    # SỬA DÒNG NÀY: Để khớp với hàm __init__(self, repo) trong Service
    unit_service = providers.Factory(
        UnitService, 
        repo=unit_repo
    )

    # ... (Giữ nguyên các service còn lại) ...