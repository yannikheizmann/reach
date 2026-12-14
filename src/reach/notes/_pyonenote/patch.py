"""Fixes for the vendored pyOneNote parser.

Adapted from the MIT-licensed `onenote-exporter` project's
`_patch_pyonenote()`: increment the OSID stream head, read
ArrayOfPropertyValues (MS-ONESTORE 2.6.9), and tolerate a terminator
node in a FileNodeListFragment. The vendored parser is Apache 2.0;
this patch is a small compatibility layer, not a fork of its format
code.
"""
import struct

from .FileNode import (FileNode, ObjectSpaceObjectStreamOfIDs,
                       PropertyID, PropertySet,
                       PrtFourBytesOfLengthFollowedByData)


def apply():
    if getattr(PropertySet, "_reach_patched", False):
        return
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

    FileNode.__init__ = patched_node_init
    PropertySet._reach_patched = True
