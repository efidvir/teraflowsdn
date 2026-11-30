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

import enum, functools
from common.proto.kpi_sample_types_pb2 import KpiSampleType
from ._GrpcToEnum import grpc_to_enum

# IMPORTANT: Entries of enum class ORM_KpiSampleTypeEnum should be named as in
#            the proto files removing the prefixes. For example, proto item
#            KpiSampleType.KPISAMPLETYPE_BYTES_RECEIVED should be declared as
#            BYTES_RECEIVED. If item name does not match, automatic mapping of
#            proto enums to database enums will fail.
class ORM_KpiSampleTypeEnum(enum.Enum):
    UNKNOWN                  = KpiSampleType.KPISAMPLETYPE_UNKNOWN                  # 0
    PACKETS_TRANSMITTED      = KpiSampleType.KPISAMPLETYPE_PACKETS_TRANSMITTED      # 101
    PACKETS_RECEIVED         = KpiSampleType.KPISAMPLETYPE_PACKETS_RECEIVED         # 102
    PACKETS_DROPPED          = KpiSampleType.KPISAMPLETYPE_PACKETS_DROPPED          # 103
    BYTES_TRANSMITTED        = KpiSampleType.KPISAMPLETYPE_BYTES_TRANSMITTED        # 201
    BYTES_RECEIVED           = KpiSampleType.KPISAMPLETYPE_BYTES_RECEIVED           # 202
    BYTES_DROPPED            = KpiSampleType.KPISAMPLETYPE_BYTES_DROPPED            # 203
    LINK_TOTAL_CAPACITY_GBPS = KpiSampleType.KPISAMPLETYPE_LINK_TOTAL_CAPACITY_GBPS # 301
    LINK_USED_CAPACITY_GBPS  = KpiSampleType.KPISAMPLETYPE_LINK_USED_CAPACITY_GBPS  # 302

    # Radio KPIs, streamed by the Ceragon driver
    RADIO_RX_LEVEL_DBM             = KpiSampleType.KPISAMPLETYPE_RADIO_RX_LEVEL_DBM             # 801
    RADIO_TX_LEVEL_DBM             = KpiSampleType.KPISAMPLETYPE_RADIO_TX_LEVEL_DBM             # 802
    RADIO_SNIR_DB                  = KpiSampleType.KPISAMPLETYPE_RADIO_SNIR_DB                  # 803
    RADIO_MSE_DB                   = KpiSampleType.KPISAMPLETYPE_RADIO_MSE_DB                   # 804
    RADIO_XPI_DB                   = KpiSampleType.KPISAMPLETYPE_RADIO_XPI_DB                   # 805
    RADIO_TX_MODULATION_ORDER      = KpiSampleType.KPISAMPLETYPE_RADIO_TX_MODULATION_ORDER      # 806
    RADIO_TX_MCS_INDEX             = KpiSampleType.KPISAMPLETYPE_RADIO_TX_MCS_INDEX             # 807
    RADIO_RX_MCS_INDEX             = KpiSampleType.KPISAMPLETYPE_RADIO_RX_MCS_INDEX             # 808
    RADIO_TX_PER_PERCENT           = KpiSampleType.KPISAMPLETYPE_RADIO_TX_PER_PERCENT           # 809
    RADIO_RX_PER_PERCENT           = KpiSampleType.KPISAMPLETYPE_RADIO_RX_PER_PERCENT           # 810
    RADIO_ERRORED_SECONDS          = KpiSampleType.KPISAMPLETYPE_RADIO_ERRORED_SECONDS          # 811
    RADIO_SEVERELY_ERRORED_SECONDS = KpiSampleType.KPISAMPLETYPE_RADIO_SEVERELY_ERRORED_SECONDS # 812
    RADIO_UNAVAILABLE_SECONDS      = KpiSampleType.KPISAMPLETYPE_RADIO_UNAVAILABLE_SECONDS      # 813
    RADIO_BACKGROUND_BLOCK_ERRORS  = KpiSampleType.KPISAMPLETYPE_RADIO_BACKGROUND_BLOCK_ERRORS  # 814


grpc_to_enum__kpi_sample_type = functools.partial(
    grpc_to_enum, KpiSampleType, ORM_KpiSampleTypeEnum)
