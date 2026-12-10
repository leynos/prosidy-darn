"""Dirty-tree domain module that keeps a single allowed inward edge to ports.

This allowed edge is present so the dirty tree can exercise the distinction
between allowed and forbidden edges. The dirty test asserts that the two
forbidden edges (``adapter_breach`` and ``external_breach``) are present; it
permits additional violations and does not assert exclusion of the legitimate
``fixture_domain -> fixture_ports`` dependency.
"""

import fixture_pkg.fixture_ports.protocols as _ports

PORTS = _ports
