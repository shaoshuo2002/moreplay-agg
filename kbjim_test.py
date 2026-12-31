# -*- coding: utf-8 -*-
# KBJ.im 测试源 v1 (2026-12-31)  只含 https://kbj.im/
import base64, hashlib, json, re, sys, time
from urllib.parse import quote, unquote
sys.path.append("..")
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider(object):
        pass

HOST = "https://kbj.im"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
CATS = [("latest", "最新"), ("Sooplive", "Sooplive"), ("Flextv", "Flextv"), ("panda", "Panda"),
        ("PopkonTV", "PopkonTV"), ("Twitch", "Twitch"), ("Kick", "Kick"), ("粉丝房", "粉丝房"),
        ("密码房", "密码房"), ("录像回放", "录像回放"), ("比基尼", "比基尼"), ("泳池台", "泳池台"),
        ("ticket", "Ticket")]

# ---------------- AES (CTR, 128/256) ----------------
_SBOX = None
def _sbox():
    global _SBOX
    if _SBOX:
        return _SBOX
    s = [0] * 256; p = q = 1
    while True:
        p = p ^ ((p << 1) & 0xFF) ^ (0x1B if p & 0x80 else 0)
        q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 0xFF
        if q & 0x80: q ^= 0x09
        x = q ^ ((q << 1 | q >> 7) & 0xFF) ^ ((q << 2 | q >> 6) & 0xFF) ^ ((q << 3 | q >> 5) & 0xFF) ^ ((q << 4 | q >> 4) & 0xFF)
        s[p] = x ^ 0x63
        if p == 1: break
    s[0] = 0x63
    _SBOX = s
    return s

def _xt(a):
    return ((a << 1) ^ (0x1B if a & 0x80 else 0)) & 0xFF

def _expand(key):
    sb = _sbox(); nk = len(key) // 4; nr = nk + 6
    w = [list(key[4 * i:4 * i + 4]) for i in range(nk)]
    rcon = 1
    for i in range(nk, 4 * (nr + 1)):
        t = list(w[i - 1])
        if i % nk == 0:
            t = t[1:] + t[:1]; t = [sb[b] for b in t]; t[0] ^= rcon; rcon = _xt(rcon)
        elif nk > 6 and i % nk == 4:
            t = [sb[b] for b in t]
        w.append([a ^ b for a, b in zip(w[i - nk], t)])
    return [sum(w[4 * r:4 * r + 4], []) for r in range(nr + 1)]

def _enc_block(blk, rk):
    sb = _sbox(); nr = len(rk) - 1
    s = [a ^ b for a, b in zip(blk, rk[0])]
    for r in range(1, nr + 1):
        s = [sb[x] for x in s]
        s = [s[(i + 4 * (i % 4)) % 16] for i in range(16)]
        if r < nr:
            n = []
            for c in range(4):
                a = s[4 * c:4 * c + 4]
                n += [_xt(a[0]) ^ _xt(a[1]) ^ a[1] ^ a[2] ^ a[3],
                      a[0] ^ _xt(a[1]) ^ _xt(a[2]) ^ a[2] ^ a[3],
                      a[0] ^ a[1] ^ _xt(a[2]) ^ _xt(a[3]) ^ a[3],
                      _xt(a[0]) ^ a[0] ^ a[1] ^ a[2] ^ _xt(a[3])]
            s = n
        s = [a ^ b for a, b in zip(s, rk[r])]
    return s

def aes_ctr(data, key, iv):
    try:
        from Crypto.Cipher import AES
        from Crypto.Util import Counter
        ctr = Counter.new(128, initial_value=int.from_bytes(iv, "big"))
        return AES.new(key, AES.MODE_CTR, counter=ctr).encrypt(data)
    except Exception:
        pass
    rk = _expand(key); c = int.from_bytes(iv, "big"); out = bytearray()
    for i in range(0, len(data), 16):
        ks = _enc_block(list(c.to_bytes(16, "big")), rk)
        out += bytes(a ^ b for a, b in zip(data[i:i + 16], ks))
        c = (c + 1) % (1 << 128)
    return bytes(out)

def _md5k(b):
    return hashlib.md5(b).hexdigest().encode()


class Spider(BaseSpider):
    def getName(self):
        return "KBJ.im测试"

    def init(self, extend=""):
        self.cache = {}

    def isVideoFormat(self, url):
        return False

    def manualVideoCheck(self):
        return False

    def destroy(self):
        pass

    # -------- http --------
    def _get(self, url, referer=HOST + "/", timeout=10):
        h = {"User-Agent": UA, "Referer": referer}
        try:
            import requests
            r = requests.get(url, headers=h, timeout=timeout)
            r.encoding = "utf-8"
            return r.text
        except ImportError:
            r = self.fetch(url, headers=h, timeout=timeout)
            return r.text

    # -------- parse --------
    def _cards(self, html):
        out, seen = [], set()
        for m in re.finditer(r'<a href="https://kbj\.im/posts/([0-9a-f]+)"[^>]*>\s*<img src="([^"]+)"[^>]*alt="([^"]*)"[\s\S]*?<time datetime="([^"]*)"', html):
            pid, pic, title, date = m.groups()
            if pid in seen:
                continue
            seen.add(pid)
            out.append({"vod_id": pid, "vod_name": self._title(title), "vod_pic": pic,
                        "vod_remarks": date})
        return out

    @staticmethod
    def _title(t):
        t = t.replace("&amp;", "&").replace("&quot;", '"').replace("&#039;", "'")
        t = re.sub(r"\s*@kbjba\s*$", "", t).strip()
        return t.lstrip("#").strip() or t

    def _pagecount(self, html, pg):
        nums = [int(x) for x in re.findall(r'[?&]page=(\d+)', html)]
        return max(nums + [pg])

    # -------- api --------
    def homeContent(self, filter):
        res = {"class": [{"type_id": t, "type_name": n} for t, n in CATS]}
        try:
            res["list"] = self._cards(self._get(HOST + "/"))
        except Exception:
            res["list"] = []
        return res

    def homeVideoContent(self):
        return {"list": []}

    def categoryContent(self, tid, pg, filter, extend):
        pg = int(pg or 1)
        if tid == "latest":
            url = HOST + "/?page=%d" % pg
        else:
            url = HOST + "/tags/%s?page=%d" % (quote(tid), pg)
        html = self._get(url)
        lst = self._cards(html)
        pc = self._pagecount(html, pg) if lst else pg
        return {"list": lst, "page": pg, "pagecount": pc, "limit": 12, "total": pc * 12}

    def searchContent(self, key, quick, pg="1"):
        pg = int(pg or 1)
        html = self._get(HOST + "/search/%s?page=%d" % (quote(key), pg))
        lst = self._cards(html)
        return {"list": lst, "page": pg, "pagecount": self._pagecount(html, pg) if lst else pg}

    def detailContent(self, ids):
        pid = ids[0]
        html = self._get(HOST + "/posts/" + pid)
        title = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", html)
        title = self._title(title.group(1)) if title else pid
        date = re.search(r'<time datetime="([^"]*)"', html)
        pics = ["https://i1.wp.com/kbj.im/images/%s.jpg" % x for x in re.findall(r'kbj\.im/images/([0-9a-f]+)\.jpg', html)]
        servers = dict(re.findall(r'data-server="([^"]+)"\s+data-url="([^"]+)"', html))
        ab = servers.get("abyss", "")
        bi = servers.get("byse", "")
        streamer = title.split()[0] if title else ""
        froms, urls = [], []
        if ab:
            slug = ab.rstrip("/").split("/")[-1]
            eps = ["本场(最高画质)$ab|%s|max" % slug, "本场720p$ab|%s|720" % slug]
            # 同主播其他场次（同页列出），点了现解析
            for c in self._cards(html):
                if c["vod_id"] != pid:
                    eps.append("%s$abp|%s" % (c["vod_name"].replace("$", " ").replace("#", " "), c["vod_id"]))
            froms.append("AB线"); urls.append("#".join(eps))
        if bi:
            froms.append("BI线(网页嗅探)"); urls.append("本场$bi|" + bi)
        vod = {"vod_id": pid, "vod_name": title, "vod_pic": pics[0] if pics else "",
               "vod_actor": streamer, "vod_year": date.group(1)[:4] if date else "",
               "vod_remarks": date.group(1) if date else "",
               "vod_content": "KBJ.im 韩国BJ录播。AB线不能放就换BI线；一场被切成约30分钟一段，同主播其他场次在AB线选集里。",
               "vod_play_from": "$$$".join(froms), "vod_play_url": "$$$".join(urls)}
        return {"list": [vod]}

    def _abyss(self, slug):
        html = self._get("https://abyssplayer.com/" + slug, referer=HOST + "/")
        d = re.search(r'const datas = "([^"]+)"', html).group(1)
        j = json.loads(base64.b64decode(d + "=" * (-len(d) % 4)).decode("latin1"))
        k = _md5k(("%s:%s:%s" % (j["user_id"], j["slug"], j["md5_id"])).encode())
        media = json.loads(aes_ctr(j["media"].encode("latin1"), k, k[:16]))
        mp4 = media["mp4"]; out = []
        for s in mp4.get("sources", []):
            dom = next((x for x in mp4.get("domains", []) if s.get("sub") and s["sub"] in x), None)
            if not dom:
                continue
            size = s["size"]
            raw = ("/mp4/%s/%s/%s?v=%s" % (j["md5_id"], s["res_id"], size, j["slug"])).encode()
            enc = aes_ctr(raw, _md5k(bytes(int(c) for c in str(size))), _md5k(bytes(int(c) for c in str(size)))[:16])
            h = base64.b64encode(base64.b64encode(enc).decode().replace("=", "").encode()).decode().replace("=", "")
            lab = str(s.get("label", ""))
            out.append((int(re.sub(r"\D", "", lab) or 0), lab, "https://%s/sora/%s/%s" % (dom, size, h)))
        out.sort(reverse=True)
        return out

    def playerContent(self, flag, id, vipFlags):
        kind, _, rest = id.partition("|")
        hdr = {"User-Agent": UA, "Referer": "https://abyssplayer.com/", "Origin": "https://abyssplayer.com"}
        if kind == "bi":
            return {"parse": 1, "jx": 0, "url": rest, "header": {"User-Agent": UA, "Referer": HOST + "/"}}
        slug, want = "", "max"
        try:
            if kind == "abp":
                html = self._get(HOST + "/posts/" + rest)
                m = re.search(r'data-server="abyss"\s+data-url="([^"]+)"', html)
                if not m:
                    b = re.search(r'data-server="byse"\s+data-url="([^"]+)"', html)
                    return {"parse": 1, "jx": 0, "url": b.group(1) if b else HOST + "/posts/" + rest,
                            "header": {"User-Agent": UA, "Referer": HOST + "/"}}
                slug = m.group(1).rstrip("/").split("/")[-1]
            else:
                slug, _, want = rest.partition("|")
            srcs = self._abyss(slug)
            if not srcs:
                raise Exception("no source")
            pick = srcs[0]
            if want != "max":
                for s in srcs:
                    if s[0] <= int(want):
                        pick = s; break
            return {"parse": 0, "jx": 0, "url": pick[2], "header": hdr}
        except Exception:
            # 解不出来就交给壳子嗅探播放页
            return {"parse": 1, "jx": 0, "url": "https://abyssplayer.com/" + slug if slug else HOST + "/",
                    "header": {"User-Agent": UA, "Referer": HOST + "/"}}

    def localProxy(self, param):
        return None
