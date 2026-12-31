# -*- coding: utf-8 -*-
# KBJ.im 测试源 v2 (2026-12-31)  只含 https://kbj.im/ ；AB线改本地代理(补头+解首64KB+fristData+分块Range)，带诊断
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
        return "KBJ.im测试v2"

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
        others = []
        for c in self._cards(html):
            if c["vod_id"] != pid:
                others.append("%s$abp|%s" % (c["vod_name"].replace("$", " ").replace("#", " "), c["vod_id"]))
        froms, urls = [], []
        if ab:
            slug = ab.rstrip("/").split("/")[-1]
            # v2: 默认走本地代理(补Referer/Origin+解首64KB加密+拼fristData+分块Range)
            froms.append("AB代理线")
            urls.append("#".join(["本场(最高画质)$abx|%s|max" % slug, "本场720p$abx|%s|720" % slug,
                                  "本场360p$abx|%s|360" % slug] + others))
            froms.append("AB直连线")
            urls.append("#".join(["本场(最高画质)直连$abd|%s|max" % slug, "本场720p直连$abd|%s|720" % slug]))
        if bi:
            froms.append("BI线(网页嗅探)")
            urls.append("本场·帖子页嗅探$bip|%s#本场·Byse页嗅探$bi|%s" % (pid, bi))
        if ab:
            froms.append("诊断")
            diag = self._diag_lines(pid)
            eps = ["点我诊断(放不了先点这个)$diag|%s|%s" % (slug, pid)]
            for i, ln in enumerate(diag):
                eps.append("%s$diagv|%d" % (ln.replace("$", " ").replace("#", " "), i))
            urls.append("#".join(eps))
        content = "KBJ.im 韩国BJ录播(测试版v2)。先用AB代理线；不行换AB直连线，再不行换BI线。" \
                  "都放不了：点『诊断』线第一集，等它报错后退出再进这个片子，诊断线会列出每一步结果，截图发千问。" \
                  "一场被切成约30分钟一段，同主播其他场次在AB代理线选集里。"
        diag = self._diag_lines(pid)
        if diag:
            content = "【上次诊断】" + "；".join(diag) + "\n" + content
        vod = {"vod_id": pid, "vod_name": title, "vod_pic": pics[0] if pics else "",
               "vod_actor": streamer, "vod_year": date.group(1)[:4] if date else "",
               "vod_remarks": date.group(1) if date else "",
               "vod_content": content,
               "vod_play_from": "$$$".join(froms), "vod_play_url": "$$$".join(urls)}
        return {"list": [vod]}

    # ================= 诊断记录 =================
    _DIAG = {}

    def _diag_file(self):
        import tempfile, os
        return os.path.join(tempfile.gettempdir(), "kbjim_diag.json")

    def _diag_load(self):
        if not Spider._DIAG:
            try:
                Spider._DIAG = json.load(open(self._diag_file()))
            except Exception:
                Spider._DIAG = {}
        return Spider._DIAG

    def _diag(self, key, msg):
        d = self._diag_load()
        lst = d.setdefault(key, [])
        lst.append(time.strftime("%H:%M:%S") + " " + msg)
        d[key] = lst[-14:]
        if key != "_last":
            d["_lastkey"] = key
        try:
            json.dump(d, open(self._diag_file(), "w"))
        except Exception:
            pass

    def _diag_lines(self, pid):
        d = self._diag_load()
        out = list(d.get(pid, []))
        slug = d.get("_slug_" + pid)
        if slug:
            out += d.get(slug, [])
        return out[-14:]

    # ================= Abyss 解析 =================
    _AB = {}

    def _ab_info(self, slug, force=False):
        c = Spider._AB.get(slug)
        if c and not force and time.time() - c["t"] < 1800:
            return c
        html = self._get("https://abyssplayer.com/" + slug, referer=HOST + "/")
        m = re.search(r'const datas = "([^"]+)"', html)
        if not m:
            raise Exception("abyss页没找到datas(页面改版或被拦,长度%d)" % len(html or ""))
        d = m.group(1)
        j = json.loads(base64.b64decode(d + "=" * (-len(d) % 4)).decode("latin1"))
        k = _md5k(("%s:%s:%s" % (j["user_id"], j["slug"], j["md5_id"])).encode())
        media = json.loads(aes_ctr(j["media"].encode("latin1"), k, k[:16]))
        c = {"t": time.time(), "j": j, "media": media}
        Spider._AB[slug] = c
        return c

    @staticmethod
    def _qnum(label):
        return int(re.sub(r"\D", "", str(label)) or 0)

    def _ab_pick(self, info, want):
        mp4 = info["media"].get("mp4") or {}
        srcs = [s for s in mp4.get("sources", []) if s.get("size") and s.get("codec", "h264") != "av1"]
        srcs.sort(key=lambda s: self._qnum(s.get("label")), reverse=True)
        if not srcs:
            return None
        if want == "max":
            return srcs[0]
        w = int(want)
        for s in srcs:
            if self._qnum(s.get("label")) <= w:
                return s
        return srcs[-1]

    @staticmethod
    def _sora_hash(path, size):
        key = _md5k(bytes(int(c) for c in str(size)))
        enc = aes_ctr(path.encode(), key, key[:16])
        return base64.b64encode(base64.b64encode(enc).decode().replace("=", "").encode()).decode().replace("=", "")

    def _whole_url(self, info, src):
        """整文件直链(下载用的地址,v1用的就是这个)"""
        j, mp4 = info["j"], info["media"]["mp4"]
        if src.get("path") and src.get("url"):
            return "%s/%s" % (src["url"].rstrip("/"), src["path"])
        dom = next((x for x in mp4.get("domains", []) if src.get("sub") and src["sub"] in x), None)
        if not dom and mp4.get("domains"):
            dom = mp4["domains"][src["size"] % len(mp4["domains"])]
        return "https://%s/sora/%s/%s" % (dom, src["size"],
                                          self._sora_hash("/mp4/%s/%s/%s?v=%s" % (j["md5_id"], src["res_id"], src["size"], j["slug"]), src["size"]))

    # ---------- 分块地址(照网页播放器 service worker 的取法) ----------
    BLK = 2 * 1024 * 1024
    ENC = 64 * 1024

    def _plan(self, info, src):
        j, mp4 = info["j"], info["media"]["mp4"]
        size = int(src["size"])
        p = {"size": size, "B": min(size, self.BLK), "md5": j["md5_id"], "res": src["res_id"]}
        if src.get("path") and src.get("url"):
            base = "%s/%s" % (src["url"].rstrip("/"), src["path"])
            p.update({"mode": "r2", "base": base, "part": int(src.get("partSize") or 0) or size,
                      "key": base.split("/")[-1]})
            return p
        doms = mp4.get("domains", [])
        dom = next((x for x in doms if src.get("sub") and src["sub"] in x), None) or (doms[size % len(doms)] if doms else None)
        p.update({"mode": "chunk", "dom": dom})
        hosts, start = [], 0
        sv = [str(x).lower() for x in (info["media"].get("services") or [])]
        if dom and "." in dom and sv:
            sub, suf = dom.lower().split(".", 1)
            if sub in sv:
                hosts = [x + "." + suf for x in sv]
                start = sv.index(sub)
        p["hosts"], p["hstart"] = hosts, start
        fd = None
        for f in mp4.get("fristDatas") or []:
            if f.get("size") == size and f.get("res_id") == src.get("res_id") and f.get("codec", "h264") == src.get("codec", "h264"):
                fd = f
                break
        if fd and fd.get("url") and int(fd.get("partSize") or 0) % p["B"] == 0:
            p["fd"] = fd["url"]
            p["fdn"] = int(fd["partSize"]) // p["B"]
            p["key"] = fd["url"].split("/")[-1]
        else:
            p["fdn"] = 0
        return p

    def _blk_reqs(self, p, k):
        """第k块要发的请求列表 [(url, range或None, 备用url列表)]"""
        B, size = p["B"], p["size"]
        a, b = k * B, min(size, (k + 1) * B) - 1
        if p["mode"] == "r2":
            out, pos = [], a
            while pos <= b:
                pi = pos // p["part"]
                pe = min(b, (pi + 1) * p["part"] - 1)
                off = pi * p["part"]
                out.append((p["base"] + (str(pi) if pi else ""), "bytes=%d-%d" % (pos - off, pe - off), []))
                pos = pe + 1
            return out
        if k < p["fdn"]:
            return [(p["fd"], "bytes=%d-%d" % (a, b), [])]
        path = "/mp4/%s/%s/%s/%s/%d" % (p["md5"], p["res"], size, B, k)
        h = self._sora_hash(path, size)
        urls = []
        if p["hosts"]:
            urls.append("https://%s/sora/%s/%s" % (p["hosts"][(p["hstart"] + k) % len(p["hosts"])], size, h))
        if p["dom"]:
            u = "https://%s/sora/%s/%s" % (p["dom"], size, h)
            if u not in urls:
                urls.append(u)
        return [(urls[0], None, urls[1:])]

    _ABH = {"User-Agent": UA, "Referer": "https://abyssplayer.com/", "Origin": "https://abyssplayer.com",
            "Accept": "*/*"}

    def _http(self):
        if getattr(Spider, "_sess", None) is None:
            import requests
            s = requests.Session()
            try:
                from requests.adapters import HTTPAdapter
                s.mount("https://", HTTPAdapter(pool_connections=8, pool_maxsize=8, max_retries=0))
            except Exception:
                pass
            Spider._sess = s
        return Spider._sess

    def _fetch_blk(self, p, k, dkey=None):
        data = b""
        for url, rng, alts in self._blk_reqs(p, k):
            got, last = None, ""
            for u in [url] + alts:
                h = dict(self._ABH)
                if rng:
                    h["Range"] = rng
                try:
                    r = self._http().get(u, headers=h, timeout=(5, 25))
                    body = r.content
                    if r.status_code in (200, 206) and body and not body[:200].lstrip().lower().startswith((b"<!doctype", b"<html")):
                        got = body
                        break
                    last = "HTTP%d %s" % (r.status_code, re.sub(r"\s+", " ", body[:120].decode("latin1", "ignore")))
                except Exception as e:
                    last = "请求异常 %s" % str(e)[:80]
            if got is None:
                if dkey:
                    self._diag(dkey, "第%d块失败 %s %s" % (k, u.split("/")[2], last))
                raise Exception("blk%d %s" % (k, last))
            data += got
        if k == 0:
            data = self._fix_head(p, data, dkey)
        return data

    def _fix_head(self, p, data, dkey=None):
        if data[4:8] == b"ftyp":
            if dkey:
                self._diag(dkey, "首块明文(ftyp正常),不用解密")
            return data
        if p.get("key") and (p["mode"] == "r2" or p["fdn"]):
            kk = _md5k(p["key"].encode())
            n = min(self.ENC, len(data))
            dec = aes_ctr(data[:n], kk, kk[:16])
            if b"ftyp" in dec[:1024]:
                if dkey:
                    self._diag(dkey, "首64KB已解密,ftyp正常")
                return dec + data[n:]
        if dkey:
            self._diag(dkey, "首块解不出ftyp,头16字节=%s" % data[:16].hex())
        return data

    _CACHE = {}

    def _blk(self, sid, p, k, dkey=None):
        ck = "%s|%d" % (sid, k)
        c = Spider._CACHE
        if ck in c:
            return c[ck]
        data = self._fetch_blk(p, k, dkey)
        c[ck] = data
        if len(c) > 10:
            for old in list(c.keys())[:len(c) - 10]:
                c.pop(old, None)
        return data

    def _prefetch(self, sid, p, k):
        nb = (p["size"] + p["B"] - 1) // p["B"]
        if k >= nb or ("%s|%d" % (sid, k)) in Spider._CACHE:
            return
        busy = getattr(Spider, "_busy", set())
        Spider._busy = busy
        if (sid, k) in busy:
            return
        busy.add((sid, k))

        def run():
            try:
                self._blk(sid, p, k)
            except Exception:
                pass
            finally:
                busy.discard((sid, k))
        import threading
        threading.Thread(target=run, daemon=True).start()

    # ================= 播放 =================
    def _proxy_base(self):
        proxy = ""
        if hasattr(self, "getProxyUrl"):
            try:
                proxy = self.getProxyUrl() or ""
            except Exception:
                proxy = ""
        if not proxy:
            proxy = "http://127.0.0.1:9978/proxy?do=py"
        if "siteKey=" not in proxy:
            proxy += ("&" if "?" in proxy else "?") + "siteKey=kbjim2"
        return proxy

    def _slug_of_post(self, pid):
        html = self._get(HOST + "/posts/" + pid)
        m = re.search(r'data-server="abyss"\s+data-url="([^"]+)"', html)
        b = re.search(r'data-server="byse"\s+data-url="([^"]+)"', html)
        return (m.group(1).rstrip("/").split("/")[-1] if m else ""), (b.group(1) if b else "")

    def playerContent(self, flag, id, vipFlags):
        parts = id.split("|")
        kind = parts[0]
        sniff_h = {"User-Agent": UA, "Referer": HOST + "/"}
        if kind == "bi":
            return {"parse": 1, "jx": 0, "url": parts[1], "header": sniff_h}
        if kind == "bip":
            return {"parse": 1, "jx": 0, "url": HOST + "/posts/" + parts[1], "header": sniff_h}
        if kind == "diagv":
            return {"parse": 0, "url": ""}
        if kind == "diag":
            return self._run_diag(parts[1], parts[2])
        slug, want = "", "max"
        try:
            if kind == "abp":
                slug, bi = self._slug_of_post(parts[1])
                if not slug:
                    return {"parse": 1, "jx": 0, "url": bi or HOST + "/posts/" + parts[1], "header": sniff_h}
                kind = "abx"
            else:
                slug, want = parts[1], parts[2] if len(parts) > 2 else "max"
            info = self._ab_info(slug)
            src = self._ab_pick(info, want)
            if not src:
                raise Exception("没有可用画质")
            if kind == "abd":
                self._diag(slug, "直连 %s %s" % (src.get("label"), self._whole_url(info, src).split("/")[2]))
                return {"parse": 0, "jx": 0, "url": self._whole_url(info, src), "header": dict(self._ABH)}
            self._diag(slug, "代理 %s 大小%dMB" % (src.get("label"), int(src["size"]) // 1048576))
            u = "%s&type=ab&s=%s&q=%s&f=v.mp4" % (self._proxy_base(), slug, quote(str(src.get("label"))))
            return {"parse": 0, "jx": 0, "url": u, "header": {"User-Agent": UA}}
        except Exception as e:
            if slug:
                self._diag(slug, "解析失败:%s" % str(e)[:80])
            return {"parse": 1, "jx": 0, "url": ("https://abyssplayer.com/" + slug) if slug else HOST + "/",
                    "header": sniff_h}

    def _run_diag(self, slug, pid):
        d = self._diag_load()
        d["_slug_" + pid] = slug
        d[slug] = []
        self._diag(slug, "开始诊断")
        try:
            t0 = time.time()
            info = self._ab_info(slug, force=True)
            mp4 = info["media"].get("mp4") or {}
            self._diag(slug, "1.abyss页OK %.1fs 画质%s" % (time.time() - t0, "/".join(str(s.get("label")) for s in mp4.get("sources", []))))
        except Exception as e:
            self._diag(slug, "1.abyss页失败:%s" % str(e)[:90])
            return {"parse": 1, "jx": 0, "url": HOST + "/posts/" + pid, "header": {"User-Agent": UA}}
        for want in ("max", "360"):
            src = self._ab_pick(info, want)
            if not src:
                continue
            p = self._plan(info, src)
            tag = "%s(%s%s)" % (src.get("label"), p["mode"], ",fd" if p.get("fdn") else "")
            try:
                t0 = time.time()
                b0 = self._fetch_blk(p, 0, slug)
                self._diag(slug, "2.%s首块OK %dKB %.1fs ftyp=%s" % (tag, len(b0) // 1024, time.time() - t0, b0[4:8] == b"ftyp"))
                nb = (p["size"] + p["B"] - 1) // p["B"]
                km = nb // 2
                t0 = time.time()
                bm = self._fetch_blk(p, km, slug)
                self._diag(slug, "3.%s中段第%d块OK %dKB %.1fs" % (tag, km, len(bm) // 1024, time.time() - t0))
            except Exception as e:
                self._diag(slug, "2.%s失败:%s" % (tag, str(e)[:90]))
            try:
                wu = self._whole_url(info, src)
                h = dict(self._ABH)
                h["Range"] = "bytes=0-15"
                r = self._http().get(wu, headers=h, timeout=(5, 15))
                self._diag(slug, "4.%s直连HTTP%d 头=%s" % (src.get("label"), r.status_code, r.content[:16].hex()))
            except Exception as e:
                self._diag(slug, "4.直连异常:%s" % str(e)[:80])
        self._diag(slug, "诊断完,退出重进看结果")
        u = "%s&type=ab&s=%s&q=%s&f=v.mp4" % (self._proxy_base(), slug, quote(str(self._ab_pick(info, "max").get("label"))))
        return {"parse": 0, "jx": 0, "url": u, "header": {"User-Agent": UA}}

    # ================= 本地代理 =================
    def localProxy(self, param):
        try:
            if isinstance(param, str):
                from urllib.parse import parse_qs
                param = {k: v[0] for k, v in parse_qs(param).items()}
            param = param or {}
            if param.get("type") != "ab":
                return [404, "text/plain", "unknown"]
            slug = param.get("s") or ""
            want = re.sub(r"\D", "", unquote(param.get("q") or "")) or "max"
            info = self._ab_info(slug)
            src = self._ab_pick(info, want)
            p = self._plan(info, src)
            sid = "%s_%s" % (slug, src.get("label"))
            size = p["size"]
            rng = ""
            for k, v in param.items():
                if str(k).lower() == "range":
                    rng = str(v)
            if not getattr(self, "_seen_" + slug, False):
                setattr(self, "_seen_" + slug, True)
                self._diag(slug, "代理收到请求 range=%s 参数=%s" % (rng or "无", ",".join(sorted(param.keys()))[:80]))
            m = re.match(r"bytes=(\d*)-(\d*)", rng.replace(" ", ""))
            if m and (m.group(1) or m.group(2)):
                if m.group(1):
                    a = int(m.group(1))
                    b = int(m.group(2)) if m.group(2) else size - 1
                else:
                    a = max(0, size - int(m.group(2)))
                    b = size - 1
            else:
                a, b = 0, size - 1
            if a >= size:
                return [416, "video/mp4", b"", {"Content-Range": "bytes */%d" % size}]
            b = min(b, size - 1)
            B = p["B"]
            k = a // B
            # 每次最多回两块(约4MB),播放器会按 Content-Range 接着要后面的
            cap_end = min(b, (k + 2) * B - 1)
            out = b""
            kk = k
            while kk * B <= cap_end:
                out += self._blk(sid, p, kk, slug)
                kk += 1
            self._prefetch(sid, p, kk)
            self._prefetch(sid, p, kk + 1)
            off = a - k * B
            chunk = out[off: off + (cap_end - a + 1)]
            e = a + len(chunk) - 1
            hdr = {"Content-Range": "bytes %d-%d/%d" % (a, e, size), "Accept-Ranges": "bytes",
                   "Content-Length": str(len(chunk)), "Content-Type": "video/mp4"}
            code = 206 if (rng or e < size - 1) else 200
            return [code, "video/mp4", chunk, hdr]
        except Exception as e:
            try:
                self._diag(param.get("s") or "_last", "代理出错:%s" % str(e)[:90])
            except Exception:
                pass
            return [502, "text/plain", "ab proxy fail: %s" % str(e)[:100]]
