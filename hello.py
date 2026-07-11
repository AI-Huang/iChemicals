#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @Date    : 2025/11/19 16:40:23
# @Author  : Kan HUANG
# @Email   : kan.huang@connect.ust.hk
# @Desc    : None

from chemicals import (
    CAS_from_any,
    MW,
    Tb,
    Tm,
    Tc,
    Pc,
    Vc,
    Hfus,
    Hfs,
    Hfl,
    Hfg,
    S0s,
    S0l,
    S0g,
)

# Search for CASRN by a common name or a unique identifier such as the IchI key
CAS_water = CAS_from_any("Water")
MW(CAS_water)  # Molecular weight [g/mol]

Tb(CAS_water)  # Normal boiling point [K]

Tm(CAS_water)  # Melting point [K]

Tc(CAS_water)  # Critical temperature [K]

Pc(CAS_water)  # Critical pressure [Pa]

Vc(CAS_water)  # Critical volume [m^3/mol]

Hfus(CAS_water)  # Heat of fusion [J/mol]