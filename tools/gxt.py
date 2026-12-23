"""GTA IV .gxt (version 4, 16-bit chars) reader / writer.

Layout: u16 version=4, u16 bits=16, "TABL" u32 size, [name[8] u32 offset]*;
each table at its offset: (name[8] unless MAIN) "TKEY" u32 size [u32 text_offset u32 hash]*,
"TDAT" u32 size, UTF-16LE zero-terminated strings (text_offset = byte offset inside TDAT).
"""
import struct


def read(path):
    d = open(path, 'rb').read()
    ver, bits = struct.unpack_from('<HH', d, 0)
    assert (ver, bits) == (4, 16) and d[4:8] == b'TABL', 'not a GTA IV gxt'
    n = struct.unpack_from('<I', d, 8)[0] // 12
    tables = []
    for i in range(n):
        name, off = struct.unpack_from('<8sI', d, 12 + i * 12)
        name = name.rstrip(b'\0').decode('ascii')
        p = off if name == 'MAIN' else off + 8
        if name != 'MAIN':
            assert d[off:off + 8].rstrip(b'\0').decode('ascii') == name
        assert d[p:p + 4] == b'TKEY', (name, d[p:p + 4])
        ksize = struct.unpack_from('<I', d, p + 4)[0]
        keys = [struct.unpack_from('<II', d, p + 8 + k * 8) for k in range(ksize // 8)]
        q = p + 8 + ksize
        assert d[q:q + 4] == b'TDAT', name
        dsize = struct.unpack_from('<I', d, q + 4)[0]
        dat = d[q + 8:q + 8 + dsize]
        entries = []
        for toff, h in keys:
            end = toff
            while dat[end:end + 2] != b'\0\0':
                end += 2
            entries.append((h, dat[toff:end].decode('utf-16-le')))
        tables.append((name, entries))
    return tables


def write(path, tables):
    head = struct.pack('<HH', 4, 16)
    tabl_size = len(tables) * 12
    body = b''
    index = b''
    base = 4 + 8 + tabl_size
    for name, entries in tables:
        off = base + len(body)
        index += struct.pack('<8sI', name.encode('ascii'), off)
        keys = b''
        dat = b''
        for h, text in entries:
            raw = text.encode('utf-16-le') + b'\0\0'
            keys += struct.pack('<II', len(dat), h)
            dat += raw
        blk = (b'' if name == 'MAIN' else name.encode('ascii').ljust(8, b'\0'))
        blk += b'TKEY' + struct.pack('<I', len(keys)) + keys + b'TDAT' + struct.pack('<I', len(dat)) + dat
        body += blk
        body += b'\0' * (-len(body) % 4)  # tables start 4-byte aligned (as in Rockstar's files)
    open(path, 'wb').write(head + b'TABL' + struct.pack('<I', tabl_size) + index + body)


def read_authoring_order(path):
    """{table: [hash, ...]} ordered by the text offset inside TDAT (= the order Rockstar wrote the lines in, i.e.
    conversation order), unlike TKEY which is sorted by hash."""
    d = open(path, 'rb').read()
    n = struct.unpack_from('<I', d, 8)[0] // 12
    out = {}
    for i in range(n):
        name, off = struct.unpack_from('<8sI', d, 12 + i * 12)
        name = name.rstrip(b'\0').decode('ascii')
        p = off if name == 'MAIN' else off + 8
        ksize = struct.unpack_from('<I', d, p + 4)[0]
        keys = [struct.unpack_from('<II', d, p + 8 + k * 8) for k in range(ksize // 8)]
        out[name] = [h for _, h in sorted(keys)]
    return out
