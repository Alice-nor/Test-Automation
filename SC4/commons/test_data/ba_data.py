#BA點位編輯
from dataclasses import dataclass
from datetime import datetime

today = datetime.now().strftime("%Y%m%d")


# ==========================
# Subsystem 子系統設定
# ==========================

@dataclass
class SubsystemTypeData:
    name: str
    custom_name: str
    icon_image_num: int


#子系統類別
class SubsystemTypeCases:

    VALID = SubsystemTypeData(
        name = f"子系統類別_{today}",
        custom_name = f"子系統類別客製_{today}",
        icon_image_num = 0,
    )

@dataclass
class SubsystemData:
    name: str
    service_type_num: int


#子系統
class SubsystemCases:

    VALID = SubsystemData(
        name = f"子系統 {today}",
        service_type_num = 0,
    )


# ==========================
# Device 設備設定
# ==========================

@dataclass
class DeviceTypeData:
    name: str
    device_type: str
    icon_pic_num: int

#設備類別
class DeviceTypeCases:

    VALID = DeviceTypeData(
        name = f"設備類別 {today}",
        device_type = f"設備類別客製名稱 {today}",
        icon_pic_num = 0,
    )

@dataclass
class DeviceData:
    ID: str
    name: str
    device_type_num :int
    subsystem_num : int

#設備
class DeviceCases:
    
    VALID = DeviceData(
        ID = f"設備ID {today}",
        name = f"設備名稱 {today}",
        device_type_num = 0,
        subsystem_num = 0
    )

# ==========================
# attribute 屬性設定
# ==========================

@dataclass
class AttributeTypeData:
    name: str
    custom_name: str

#屬性類別
class AttributeTypeCases:
    VALID = AttributeTypeData(
        name = f"設備屬性名稱 {today}",
        custom_name = f"設備客製名稱 {today}",
    )

@dataclass
class AttributeData:
    ID: str
    name : str
    attribute_type: str

#屬性
class AttributeCases:
    VALID = AttributeData(
        ID = f"屬性ID {today}",
        name = f"屬性名稱 {today}",
        attribute_type = "AO"
    )