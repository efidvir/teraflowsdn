# Copyright 2022-2026 ETSI SDG TeraFlowSDN (TFS) (https://tfs.etsi.org/)
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# The context component stores a device's drivers and an endpoint's KPI sample types as database enums that mirror
# the proto enums by name. A proto value without its database member is stored as NULL, and every read of the device
# then fails. These tests check that what the Ceragon driver adds to the proto enums has its database member: the
# driver kind CERAGON, and the radio KPI sample types its endpoints declare.

from common.proto.context_pb2 import DeviceDriverEnum
from common.proto.kpi_sample_types_pb2 import KpiSampleType
from context.service.database.models.enums.DeviceDriver import ORM_DeviceDriverEnum, grpc_to_enum__device_driver
from context.service.database.models.enums.KpiSampleType import ORM_KpiSampleTypeEnum, grpc_to_enum__kpi_sample_type

RADIO_KPI_SAMPLE_TYPES = [value for name, value in KpiSampleType.items() if name.startswith('KPISAMPLETYPE_RADIO_')]

def test_ceragon_driver_has_its_database_member():
    orm_driver = grpc_to_enum__device_driver(DeviceDriverEnum.DEVICEDRIVER_CERAGON)
    assert orm_driver is ORM_DeviceDriverEnum.CERAGON
    assert orm_driver.value == DeviceDriverEnum.DEVICEDRIVER_CERAGON

def test_radio_kpi_sample_types_have_their_database_members():
    assert len(RADIO_KPI_SAMPLE_TYPES) == 14
    for value in RADIO_KPI_SAMPLE_TYPES:
        orm_kpi_sample_type = grpc_to_enum__kpi_sample_type(value)
        assert orm_kpi_sample_type is not None, KpiSampleType.Name(value)
        assert orm_kpi_sample_type.value == value
        assert isinstance(orm_kpi_sample_type, ORM_KpiSampleTypeEnum)
