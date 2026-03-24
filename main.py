from dataclasses import dataclass
from typing import List

import requests
from dacite import from_dict
from dotenv import dotenv_values

config = dotenv_values(".secrets.env")
eregnskab_host = "https://publicapi.e-regnskab.dk/"
eregnskab_token = config["e-regnskab.token"]
if eregnskab_token is None:
    raise ValueError("Missing eRegnskab token")


@dataclass
class Appointment:
    hnAppointmentID: int
    appointmentNumber: str
    subject: str


class ERegnskab:
    def __init__(self, host: str, token: str):
        self.host = host
        self.token = token

    def get_open_appointments(self) -> List[Appointment]:
        return [
            from_dict(data_class=Appointment, data=e)
            for e in requests.get(
                eregnskab_host + "/Appointment/Standard/?open=true",
                headers={"ApiKey": self.token},
            ).json()
        ]


er = ERegnskab(eregnskab_host, eregnskab_token)

print("###########################", er.get_open_appointments())
