from ipaddress import IPv4Interface
from typing import Optional, List

from pydantic import BaseModel, ConfigDict, Field, IPvAnyAddress, PositiveInt, ValidationError, field_validator

import dataclasses


@dataclasses.dataclass
class Test:
    name: str
    value: int


class DeviceVlanRow(BaseModel):
    """
    One row from device3.csv (NOC VLAN config).
    """
    model_config = ConfigDict(extra="forbid")

    main_gs_switch: str = Field(alias="MAIN GS Switch")
    vlan_id: PositiveInt = Field(alias="Vlan ID", le=4094)
    description: str = Field(alias="Descriptions")

    vrrp_vip_gw: IPvAnyAddress = Field(alias="VRRP VIP GW")

    master_router: str = Field(alias="Master Router")
    master_interface: str = Field(alias="Master Interface")
    master_ip: str = Field(alias="Master IP")

    backup_router: str = Field(alias="Backup Router")
    backup_interface: str = Field(alias="Backup Interface")
    backup_ip: str = Field(alias="Backup IP")

    dhcp: str = Field(alias="DHCP")
    routing_instance: Optional[str] = Field(alias="Routing-instance ", default=None)
    comment: Optional[str] = Field(alias="Comment", default=None)

    
    @field_validator("master_ip", "backup_ip")
    def validate_ip_with_cidr(cls, v: str) -> str:
        try:
            IPv4Interface(v)
        except ValueError as exc:
            raise ValueError(f"Invalid IPv4 interface (IP/CIDR): {v}") from exc
        return v