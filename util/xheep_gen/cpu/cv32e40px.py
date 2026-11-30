from typing import Optional

from .cv32e40p import cv32e40p


class cv32e40px(cv32e40p):
    """
    CV32E40P with the eXtension Interface (CV-X-IF) for custom coprocessors.
    """

    def __init__(
        self,
        fpu: Optional[bool] = None,
        fpu_addmul_lat: Optional[int] = None,
        fpu_others_lat: Optional[int] = None,
        zfinx: Optional[bool] = None,
        corev_pulp: Optional[bool] = None,
        num_mhpmcounters: Optional[int] = None,
    ):
        super().__init__(
            fpu, fpu_addmul_lat, fpu_others_lat, zfinx, corev_pulp, num_mhpmcounters
        )
        self.name = "cv32e40px"

    def get_sv_str(self, param_name: str) -> str:
        """
        Get the SystemVerilog string representation of a parameter.
        :param param_name: Name of the parameter.
        :return: SystemVerilog string representation of the parameter.
        """
        if not self.is_defined(param_name):
            return ""

        return super().get_sv_str(param_name)
