"""Fixes for the vendored pyOneNote parser.

Adapted from the MIT-licensed `onenote-exporter` project's
`_patch_pyonenote()`: increment the OSID stream head, read
ArrayOfPropertyValues (MS-ONESTORE 2.6.9), and tolerate a terminator
node in a FileNodeListFragment. The vendored parser is Apache 2.0;
this patch is a small compatibility layer, not a fork of its format
code.

It also names the ink object and property ids from the OneNote object
model (MS-ONE plus the publicly documented ink extension used by
onenote.rs and inkterop), and reads the property set of read-only
object declarations so a page's stroke properties are reachable.
"""
import struct

from .FileNode import (FileNode, JCID, ObjectSpaceObjectPropSet,
                       ObjectSpaceObjectStreamOfIDs, PropertyID,
                       PropertySet, PrtFourBytesOfLengthFollowedByData)

#: JCIDs for the ink hierarchy (MS-ONE object model, ink extension).
INK_JCIDS = {
    0x00060014: "jcidInkContainer",
    0x0002003B: "jcidInkDataNode",
    0x00020047: "jcidInkStrokeNode",
    0x00120048: "jcidStrokePropertiesNode",
}

#: Full property ids (type bits included) for the ink hierarchy.
INK_PROPERTIES = {
    0x20003415: "InkData",
    0x24003416: "InkStrokes",
    0x20003409: "InkStrokeProperties",
    0x1C00340B: "InkPath",
    0x1C00340A: "InkDimensions",
    0x1400340F: "InkColor",
    0x1400340D: "InkWidth",
    0x1400340C: "InkHeight",
    0x0C003412: "InkPenTip",
    0x0C003413: "InkRasterOperation",
    0x0C003414: "InkTransparency",
    0x14001C46: "InkScalingX",
    0x14001C47: "InkScalingY",
    0x1C003418: "InkBoundingBox",
    0x24001C1F: "ContentChildNodesOfInkContainer",
    0x08003419: "InkAntialised",
    0x0800341A: "InkFitToCurve",
    0x0800341B: "InkIgnorePressure",
    0x0C00341C: "InkBias",
    0x1400349E: "EmbeddedInkStartX",
    0x1400349F: "EmbeddedInkStartY",
    0x140034A0: "EmbeddedInkWidth",
    0x140034A1: "EmbeddedInkHeight",
    0x140034A2: "EmbeddedInkOffsetHorizontal",
    0x140034A3: "EmbeddedInkOffsetVertical",
}


def apply():
    if getattr(PropertySet, "_reach_patched", False):
        return
    JCID._jcid_name_mapping.update(INK_JCIDS)
    PropertyID._property_id_name_mapping.update(INK_PROPERTIES)

    def property_name(self):
        value = self.value
        if (value >> 31) & 1:
            value &= 0x7FFFFFFF
        return PropertyID._property_id_name_mapping.get(value, "Unknown")

    PropertyID.get_property_name = property_name
    original_read = ObjectSpaceObjectStreamOfIDs.read

    def read(self):
        res = None
        if self.head < len(self.body):
            res = self.body[self.head]
            self.head += 1
        return res

    ObjectSpaceObjectStreamOfIDs.read = read
    original_init = PropertySet.__init__

    def patched_init(self, file, OIDs=None, OSIDs=None, ContextIDs=None,
                     document=None):
        self.current = file.tell()
        (self.cProperties,) = struct.unpack("<H", file.read(2))
        self.rgPrids = []
        self.indent = ""
        self.document = document
        self.current_revision = document.cur_revision if document else None
        self._formated_properties = None
        for _ in range(self.cProperties):
            self.rgPrids.append(PropertyID(file))
        self.rgData = []
        for i in range(self.cProperties):
            ptype = self.rgPrids[i].type
            if ptype == 0x1:
                self.rgData.append(None)
            elif ptype == 0x2:
                self.rgData.append(self.rgPrids[i].boolValue)
            elif ptype == 0x3:
                self.rgData.append(struct.unpack("c", file.read(1))[0])
            elif ptype == 0x4:
                self.rgData.append(struct.unpack("2s", file.read(2))[0])
            elif ptype == 0x5:
                self.rgData.append(struct.unpack("4s", file.read(4))[0])
            elif ptype == 0x6:
                self.rgData.append(struct.unpack("8s", file.read(8))[0])
            elif ptype == 0x7:
                self.rgData.append(
                    PrtFourBytesOfLengthFollowedByData(file, self))
            elif ptype in (0x8, 0x9):
                count = 1
                if ptype == 0x9:
                    (count,) = struct.unpack("<I", file.read(4))
                self.rgData.append(
                    PropertySet.get_compact_ids(OIDs, count))
            elif ptype in (0xA, 0xB):
                count = 1
                if ptype == 0xB:
                    (count,) = struct.unpack("<I", file.read(4))
                self.rgData.append(
                    PropertySet.get_compact_ids(OSIDs, count))
            elif ptype in (0xC, 0xD):
                count = 1
                if ptype == 0xD:
                    (count,) = struct.unpack("<I", file.read(4))
                self.rgData.append(
                    PropertySet.get_compact_ids(ContextIDs, count))
            elif ptype == 0x10:
                (arr_count,) = struct.unpack("<I", file.read(4))
                child_sets = []
                if arr_count > 0:
                    _arr_prid = PropertyID(file)
                    for _ in range(arr_count):
                        child_sets.append(PropertySet(
                            file, OIDs, OSIDs, ContextIDs, document))
                self.rgData.append(child_sets)
            elif ptype == 0x11:
                self.rgData.append(PropertySet(
                    file, OIDs, OSIDs, ContextIDs, document))
            else:
                raise ValueError(
                    "rgPrids[%d].type 0x%x is not valid" % (i, ptype))

    PropertySet.__init__ = patched_init
    original_node_init = FileNode.__init__

    def patched_node_init(self, file, document):
        try:
            original_node_init(self, file, document)
        except AttributeError:
            header = getattr(self, "file_node_header", None)
            fnid = getattr(header, "file_node_id", None)
            if fnid in (0, 255):
                if not hasattr(self, "data"):
                    self.data = None
                if not hasattr(self, "children"):
                    self.children = []
            else:
                raise
        header = getattr(self, "file_node_header", None)
        if getattr(header, "file_node_type", "") not in (
                "ReadOnlyObjectDeclaration2RefCountFND",
                "ReadOnlyObjectDeclaration2LargeRefCountFND"):
            return
        if hasattr(self, "propertySet"):
            return
        base = getattr(getattr(self, "data", None), "base", None)
        ref = getattr(base, "ref", None)
        if ref is None or ref.isFcrNil():
            return
        position = file.tell()
        try:
            file.seek(ref.stp)
            self.propertySet = ObjectSpaceObjectPropSet(file, document)
        finally:
            file.seek(position)

    FileNode.__init__ = patched_node_init
    PropertySet._reach_patched = True
