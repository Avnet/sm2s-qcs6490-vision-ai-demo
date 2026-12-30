#!/usr/bin/env python3
"""Fetches the Qualcomm AI Runtime libraries that the NPU path needs, straight from Qualcomm's
public download, without loading the whole archive (1.5 GB). Usage: fetch_qnn.py <target folder>"""
import io, os, sys, urllib.request, zipfile

VERSION = "2.41.0.251128"
URL = ("https://softwarecenter.qualcomm.com/api/download/software/sdks/"
       "Qualcomm_AI_Runtime_Community/All/%s/v%s.zip" % (VERSION, VERSION))
HOST = ("libQnnTFLiteDelegate.so", "libQnnHtp.so", "libQnnHtpPrepare.so", "libQnnHtpV68Stub.so",
        "libQnnSystem.so", "libQnnHtpNetRunExtensions.so")
DSP = ("libQnnHtpV68Skel.so", "libQnnHtpV68.so", "libCalculator_skel.so")


class Remote:
    """A file object over HTTP range requests, with a simple read-ahead."""
    def __init__(self, url):
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"Range": "bytes=0-0"}))
        self.url = r.geturl()
        self.size = int(r.headers["Content-Range"].split("/")[1])
        self.pos = 0
        self.buf, self.start = b"", 0
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos
    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos
    def read(self, n=-1):
        if n < 0: n = self.size - self.pos
        n = min(n, self.size - self.pos)
        if n <= 0: return b""
        if not (self.start <= self.pos and self.pos + n <= self.start + len(self.buf)):
            # Read ahead 4 MiB, and for reads near the end start 4 MiB early: the list of
            # contents sits there and is read in small steps backwards.
            first = self.pos if self.pos < self.size - (8 << 20) else max(0, min(self.pos, self.size - (8 << 20)))
            end = min(self.size, max(self.pos + n, first + (8 << 20))) - 1
            q = urllib.request.Request(self.url, headers={"Range": "bytes=%d-%d" % (first, end)})
            self.buf, self.start = urllib.request.urlopen(q).read(), first
        o = self.pos - self.start
        self.pos += n
        return self.buf[o:o + n]


def main():
    out = sys.argv[1]
    os.makedirs(os.path.join(out, "rfsa", "adsp"), exist_ok=True)
    z = zipfile.ZipFile(Remote(URL))
    names = z.namelist()
    def pick(folder, lib):
        c = [n for n in names if n.endswith("/lib/%s/%s" % (folder, lib))]
        if not c: sys.exit("Not in the archive: %s/%s" % (folder, lib))
        return c[0]
    todo = [(pick("aarch64-oe-linux-gcc11.2", l), os.path.join(out, l)) for l in HOST]
    todo += [(pick("hexagon-v68/unsigned", l), os.path.join(out, "rfsa", "adsp", l)) for l in DSP]
    for src, dst in todo:
        with z.open(src) as f, open(dst, "wb") as g:
            g.write(f.read())
        print("%9d  %s" % (os.path.getsize(dst), dst))
    lic = [n for n in names if n.upper().endswith("LICENSE.PDF") or n.upper().endswith("LICENSE.TXT") or n.upper().endswith("/LICENSE")]
    for n in lic[:2]:
        with z.open(n) as f, open(os.path.join(out, os.path.basename(n)), "wb") as g: g.write(f.read())
        print("licence file:", n)

main()
