"""LD XML <-> Rungiec converter (v1).

xml2rungiec: IEC 61131-10 LD XML (standard or with the Omron extension) -> Rungiec fragments.
rungiec2xml: Rungiec fragments -> standard IEC 61131-10 LD XML.
Both directions share the rung graph and canonical form of model.py.
"""

import os
import sys

sys.dont_write_bytecode = True

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)
