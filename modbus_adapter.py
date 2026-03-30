from __future__ import annotations

from typing import List

from pymodbus.client import ModbusTcpClient
from pymodbus.exceptions import ModbusException


class ModbusTCPClient:
    """Thin adapter around pymodbus client for polling holding registers."""

    def __init__(self, host: str, port: int = 502, timeout: float = 3.0, unit_id: int = 1) -> None:
        self.host = host
        self.port = port
        self.timeout = timeout
        self.unit_id = unit_id
        self._client = ModbusTcpClient(host=host, port=port, timeout=timeout)

    def connect(self) -> bool:
        """Open TCP connection to the PLC/device."""
        return self._client.connect()

    def read_holding_registers(self, address: int, count: int) -> List[int]:
        """Read a continuous range of holding registers.

        Raises:
            ConnectionError: if adapter is not connected.
            RuntimeError: if the Modbus response indicates an error.
        """
        if not self._client.connected:
            raise ConnectionError(f"Not connected to Modbus endpoint {self.host}:{self.port}")

        try:
            response = self._client.read_holding_registers(
                address=address,
                count=count,
                device_id=self.unit_id,
            )
        except ModbusException as exc:
            raise RuntimeError(f"Modbus read failed: {exc}") from exc

        if response.isError():
            raise RuntimeError(
                f"Device returned Modbus error while reading address={address}, count={count}"
            )

        return list(response.registers)

    def close(self) -> None:
        """Close TCP connection."""
        self._client.close()
