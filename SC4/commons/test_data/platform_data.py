#平台事件總覽
from dataclasses import dataclass
from datetime import datetime
from commons.test_data.ba_data import SubsystemCases, DeviceCases, AttributeCases

today = datetime.now().strftime("%Y%m%d")

@dataclass
class BaseEventData:
    #step2
    point_system: str
    point_system_num: int

    #step3
    interaction_system : str
    interaction_system_num: int

    #step4
    contact_group_name: str
    contact_name: str
    notify_email: str


#基本事件資訊
class BaseEventCases:
    VALID = BaseEventData(
        #step2
        point_system = SubsystemCases.VALID.name,
        point_system_num = 0,

        #step3
        interaction_system = SubsystemCases.VALID.name,
        interaction_system_num = 0,

        #step4
        contact_group_name = None,
        contact_name = "Admin",
        notify_email = "電子郵件"

    )


# ==========================
# Step1
# ==========================

@dataclass
class urgentEventData:
    urgent_event_name: str
    event_level_urgent_num: int
    event_category_urgent_num: int

#緊急事件資訊
class urgentEventCases:
    VALID = urgentEventData(
        urgent_event_name = f"自動化測試新增緊急事件 {today}",
        event_level_urgent_num = 1, #緊急
        event_category_urgent_num = 0, #緊急警報
    )

@dataclass
class normalEventData:
    normal_event_name: str
    event_level_normal_num: int
    event_category_normal_num: int

#一般事件資訊
class normalEventCases:
    VALID = normalEventData(
        normal_event_name = f"自動化測試新增一般事件 {today}",
        event_level_normal_num = 0, #一般
        event_category_normal_num = 2, #一般警報
    )

# ==========================
# Step2
# ==========================


@dataclass
class deviceEventData:
    device_event_type_num: int
    point_item: str
    point_item_num: int

#觸發設備
class deviceEventCases:
    VALID = deviceEventData(
        device_event_type_num = 0,
        point_item = DeviceCases.VALID.ID,
        point_item_num = 0,
    )

@dataclass
class numericEventData:
    numeric_event_type_num: int
    point_item: str
    point_item_num: int

#觸發數值
class numericEventCases:
    VALID = numericEventData(
        numeric_event_type_num = 1,
        point_item = AttributeCases.VALID.name,
        point_item_num = 0,
    )


# ==========================
# Step3
# ==========================


@dataclass
class interactionDeviceData:
    select_map: str
    name: str
    name_num: int

#連動設備
class interactionDeviceCases:
    VALID = interactionDeviceData(
        select_map = "設備點位",
        name = DeviceCases.VALID.name,
        name_num = 0
    )

@dataclass
class interactionAttributeData:
    select_map: str
    name: str
    name_num: int

#連動屬性
class interactionAttributeCases:
    VALID = interactionAttributeData(
        select_map = "屬性點位",
        name = AttributeCases.VALID.name,
        name_num = 0
    )


# ==========================
# Check Event
# ==========================

@dataclass
class eventRecordData:
    event_status: str
    trigger_event: str
    interaction_status: str
    notification_status: str
    interaction_result: str
    notification_result: str

#事件詳細跳窗
class eventRecordCases:
    VALID = eventRecordData(
        event_status = "啟動",
        trigger_event = "數值事件",
        interaction_status = "啟動",
        notification_status = "啟動",
        interaction_result = "進行中",
        notification_result = "成功"
    )


# ==========================
# Error Log
# ==========================

@dataclass
class errorData:
    sybsystem_name: str
    event_name: str
    event_dialog: str
    close_interaction: str
    close_notification: str

#錯誤訊息
class errorCases:
    VALID = errorData(
        sybsystem_name = "子系統名稱異常",
        event_name = "事件名稱異常",
        event_dialog = "事件跳窗未正常顯示",
        close_interaction = "關閉連動動作",
        close_notification = "關閉連動通知"
    )
    