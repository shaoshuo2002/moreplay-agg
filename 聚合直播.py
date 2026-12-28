import base64
import hashlib
import json
import random
import re
import string
import sys
import threading
import time
from urllib.parse import quote, urljoin, unquote
sys.path.append("..")
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider(object):
        def fetch(self, url, headers=None, **kw):
            import requests
            r = requests.get(url, headers=headers or {}, timeout=kw.get("timeout", 5))
            class R(object):
                pass
            o = R(); o.text = r.text; o.content = r.content
            o.url = r.url; o.status_code = r.status_code
            return o
        def log(self, *a):
            print(*a)

class Spider(BaseSpider):
    UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
          "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    DUA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
           "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
    # (tid, 分类名) 左边小窗跟鲍鱼tv一样: 顶层是站, filters 里选分类
    CATS = [
        ("cb|female", "Chaturbate·女"), ("cb|asia", "Chaturbate·亚洲"),
        ("cb|asia_female", "Chaturbate·亚洲女"), ("cb|chinese", "Chaturbate·中国"),
        ("cb|all", "Chaturbate·全部"), ("cb|couple", "Chaturbate·情侣"),
        ("cb|trans", "Chaturbate·变性"),
        ("sc|all", "Stripchat·全部"), ("sc|chinese", "Stripchat·中国"),
        ("sc|asia", "Stripchat·亚洲"), ("sc|couple", "Stripchat·情侣"),
        ("sc|trans", "Stripchat·变性"),
        ("bonga|female", "Bongacams·女"), ("bonga|asian", "Bongacams·亚洲"),
        ("bonga|all", "Bongacams·全部"), ("bonga|couples", "Bongacams·情侣"),
        ("bonga|trans", "Bongacams·变性"), ("bonga|new-models", "Bongacams·新模"),
        ("bonga|latina", "Bongacams·拉丁"), ("bonga|ebony", "Bongacams·黑人"),
        ("bonga|mature", "Bongacams·熟女"),
        ("mfc|top", "MyFreeCams·热门"), ("mfc|new", "MyFreeCams·新模"),
        ("mfc|active", "MyFreeCams·活跃"),
        ("xlove|girls", "XloveCam·女"), ("xlove|all", "XloveCam·全部"),
        ("xlove|couples", "XloveCam·情侣"), ("xlove|trans", "XloveCam·变性"),
        ("dream|girls", "Dreamcam·女"), ("dream|all", "Dreamcam·全部"),
        ("cams|female", "Cams·女"), ("cams|all", "Cams·全部"),
        ("cams|trans", "Cams·变性"),
        ("f4f|all", "Flirt4Free·全部"), ("f4f|Asian", "Flirt4Free·亚洲"),
        ("f4f|MILF", "Flirt4Free·熟女"), ("f4f|Latina", "Flirt4Free·拉丁"),
        ("f4f|Big Boobs", "Flirt4Free·大胸"),
        ("jm|girl", "Jerkmate·女"), ("jm|couple", "Jerkmate·情侣"),
        ("jm|trans", "Jerkmate·变性"), ("jm|girl/milf", "Jerkmate·熟女"),
        ("jm|girl/latina", "Jerkmate·拉丁"),
    ]
    SITE_ORDER = ["cb", "sc", "bonga", "mfc", "xlove", "dream", "cams", "f4f", "jm"]
    SITE_NAME = {"cb": "Chaturbate", "sc": "Stripchat", "bonga": "Bongacams",
                 "mfc": "MyFreeCams", "xlove": "XloveCam", "dream": "Dreamcam",
                 "cams": "Cams", "f4f": "Flirt4Free", "jm": "Jerkmate"}
    SC_MIRRORS = ["https://xlivesex.com", "https://zh.xlivesex.com",
                  "https://zh.stripchats.io", "https://stripchats.io",
                  "https://zh.stripol.com", "https://stripchat.global",
                  "https://stripchat.cam", "https://stripchat.com"]
    SC_KEY_MAP = {
        "Zokee2OhPh9kugh4": "Quean4cai9boJa5a", "Zeechoej4aleeshi": "ubahjae7goPoodi6",
        "Ook7quaiNgiyuhai": "EQueeGh2kaewa3ch", "Fq6m2TO2ZeBkRPm9": "xb6di1NF9EFXHUwb",
        "GrRncsoByZmsiT6L": "NigHYyOD9l4rvAEb", "1Dzcc6OjP73LKbtI": "Y64UVwX5RrIWnOLp",
        "N2oLovTIXb0o28Uj": "ABE7Sj8jh3oPM2ae", "NTK9aqcLmNFMWrpQ": "tOcYOap4Ty1l9Jzb",
        "7uUnbD0jMCB9GH32": "lzCQ6QBTnLpB0zMF", "Ohi7eTRBpkAuML0l": "kExe29N2sLFrHGqu",
        "OLzu7QlySkG2fVRn": "CsovScFH9VirSJ4Z",
    }
    _cache = {}
    _pic_cache = {}
    _lock = threading.Lock()

    def getName(self):
        return "聚合直播"
    def init(self, extend=""):
        if getattr(Spider, "_warmed", False):
            return
        Spider._warmed = True
        def _warm():
            from concurrent.futures import ThreadPoolExecutor
            tids = ("cb|female", "sc|all", "bonga|female", "mfc|top",
                    "xlove|girls", "dream|girls", "cams|female", "f4f|all", "jm|girl")
            def one(tid):
                try:
                    items = self._list(tid, 1)
                    self._prefetch_pics(items, wait=6)
                except Exception:
                    pass
            with ThreadPoolExecutor(max_workers=5) as ex:
                list(ex.map(one, tids))
        try:
            threading.Thread(target=_warm, daemon=True).start()
        except Exception:
            pass
    def getDependence(self):
        return []
    def isVideoFormat(self, url):
        return bool(re.search(r"\.(mp4|m3u8)(\?|$)", url or "", re.I))
    def manualVideoCheck(self):
        return False
    def destroy(self):
        pass

    # ---------- 通用抓取/缓存 ----------
    def _get(self, url, referer=None, ua=None, timeout=6, headers=None, data=None, session=None):
        import requests
        h = {"User-Agent": ua or self.UA, "Accept-Language": "en-US,en;q=0.9"}
        if referer:
            h["Referer"] = referer
        if headers:
            h.update(headers)
        for _ in range(2):
            try:
                if data is not None:
                    r = (session or requests).post(url, headers=h, data=data, timeout=timeout)
                else:
                    r = (session or requests).get(url, headers=h, timeout=timeout)
                if r.status_code == 200 and r.content:
                    return r
            except Exception:
                pass
        return None
    def _text(self, url, referer=None, ua=None, timeout=6, headers=None, session=None):
        r = self._get(url, referer, ua, timeout, headers, session=session)
        return r.text if r is not None else ""
    def _cached(self, key, ttl, fn):
        now = time.time()
        with Spider._lock:
            hit = Spider._cache.get(key)
            if hit and now - hit[0] < ttl:
                return hit[1]
        val = fn()
        if val:
            with Spider._lock:
                Spider._cache[key] = (now, val)
        return val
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
            proxy += ("&" if "?" in proxy else "?") + "siteKey=baoyulive"
        return proxy
    def _pic_url(self, url):
        if not url:
            return ""
        if url.startswith("//"):
            url = "https:" + url
        proxy = self._proxy_base()
        sep = "&" if "?" in proxy else "?"
        return "%s%surl=%s&type=pic" % (proxy, sep, quote(base64.b64encode(url.encode()).decode()))
    def _pic_referer(self, url):
        for host, ref in (("mmcdn", "https://chaturbate.com/"),
                          ("strpst", "https://stripchat.com/"),
                          ("bgicdn", "https://bongacams2.com/"),
                          ("mfcimg", "https://share.myfreecams.com/"),
                          ("wlresources", "https://www.xlovecam.com/"),
                          ("dreamcam", "https://dreamcam.com/"),
                          ("streamray", "https://cams.com/"),
                          ("vscdns", "https://www.flirt4free.com/"),
                          ("icfcdn", "https://jerkmate.com/")):
            if host in url:
                return ref
        return None
    def _pic_fetch(self, url):
        with Spider._lock:
            hit = Spider._pic_cache.get(url)
        if hit:
            return hit
        r = self._get(url, self._pic_referer(url), timeout=5)
        if r is None or len(r.content) < 500:
            return [502, "text/plain", "pic fail"]
        data = r.content
        if len(data) > 60000:
            try:
                from PIL import Image
                import io
                im = Image.open(io.BytesIO(data)).convert("RGB")
                if im.width > 480:
                    im = im.resize((480, int(im.height * 480 / im.width)))
                buf = io.BytesIO()
                im.save(buf, "JPEG", quality=72)
                data = buf.getvalue()
            except Exception:
                pass
        out = [200, "image/jpeg", data]
        with Spider._lock:
            if len(Spider._pic_cache) > 600:
                Spider._pic_cache.clear()
            Spider._pic_cache[url] = out
        return out
    def _prefetch_pics(self, items, wait=1.4):
        urls = []
        for v in items:
            raw = v.get("_pic_raw") or ""
            if raw and raw not in Spider._pic_cache:
                urls.append(raw)
        if not urls:
            return
        from concurrent.futures import ThreadPoolExecutor
        ex = ThreadPoolExecutor(max_workers=12)
        futs = [ex.submit(self._pic_fetch, u) for u in urls]
        deadline = time.time() + wait
        for f in futs:
            try:
                f.result(timeout=max(0.05, deadline - time.time()))
            except Exception:
                pass
        ex.shutdown(wait=False, cancel_futures=True)

    # ---------- 首页/分类 ----------
    def _groups(self):
        sites = {}
        for tid, name in self.CATS:
            sites.setdefault(tid.split("|")[0], []).append((tid, name))
        return [("group|site:" + s, self.SITE_NAME[s], sites[s])
                for s in self.SITE_ORDER if s in sites]
    def homeContent(self, filter):
        classes, filters = [], {}
        for gid, gname, cats in self._groups():
            classes.append({"type_id": gid, "type_name": gname})
            filters[gid] = [{"key": "cat", "name": "分类",
                             "value": [{"n": n.split("·", 1)[1], "v": str(i)}
                                       for i, (t, n) in enumerate(cats)]}]
        return {"class": classes, "filters": filters,
                "list": self.homeVideoContent().get("list") or []}
    def homeVideoContent(self):
        items = self._list("cb|female", 1)[:10] or self._list("sc|all", 1)[:10]
        return {"list": self._out(items)}
    def _resolve_tid(self, tid, extend):
        if tid.startswith("group|site:"):
            site = tid.split(":")[1]
            cats = [(t, n) for t, n in self.CATS if t.split("|")[0] == site]
            idx = 0
            try:
                idx = int((extend or {}).get("cat") or 0)
            except Exception:
                idx = 0
            return cats[min(max(idx, 0), len(cats) - 1)][0]
        return tid
    def categoryContent(self, tid, pg, filter, extend):
        tid = self._resolve_tid(tid, extend)
        pg = max(1, int(pg or 1))
        items = self._list(tid, pg)
        self._prefetch_pics(items)
        def _next():
            try:
                nxt = self._list(tid, pg + 1)
                self._prefetch_pics(nxt, wait=6)
            except Exception:
                pass
        try:
            threading.Thread(target=_next, daemon=True).start()
        except Exception:
            pass
        return {"list": self._out(items), "page": pg, "pagecount": pg + 5,
                "limit": 30, "total": (pg + 5) * 30}
    def _out(self, items):
        return [{"vod_id": v["vod_id"], "vod_name": v["vod_name"],
                 "vod_pic": self._pic_url(v.get("_pic_raw") or ""),
                 "vod_remarks": v.get("vod_remarks") or "直播"} for v in items]
    def _list(self, tid, pg):
        site, kind = tid.split("|", 1)
        key = "list:%s:%d" % (tid, pg)
        return self._cached(key, 45, lambda: self._list_once(site, kind, pg)) or []
    def _list_once(self, site, kind, pg):
        fn = {"cb": self._cb_list, "sc": self._sc_list, "bonga": self._bonga_list,
              "mfc": self._mfc_list, "xlove": self._xlove_list,
              "dream": self._dream_list, "cams": self._cams_list,
              "f4f": self._f4f_list, "jm": self._jm_list}.get(site)
        if not fn:
            return []
        try:
            return fn(kind, pg)[:30]
        except Exception:
            return []

    # ---------- Chaturbate ----------
    def _cb_rooms(self, params):
        for host in ("zh.chaturbate.com", "chaturbate.global", "cb.xxx", "chaturbate.com"):
            raw = self._text("https://%s/api/ts/roomlist/room-list/?%s" % (host, params),
                             "https://%s/" % host, timeout=5,
                             headers={"Accept": "application/json",
                                      "X-Requested-With": "XMLHttpRequest"})
            try:
                rooms = json.loads(raw).get("rooms") or []
            except Exception:
                rooms = []
            if rooms:
                return rooms
        return []
    def _cb_list(self, kind, pg):
        if kind == "chinese":
            if pg > 1:
                return []
            from concurrent.futures import ThreadPoolExecutor
            params = ("limit=90&offset=0&keywords=chinese",
                      "limit=90&offset=0&keywords=chinese%20girl",
                      "limit=90&offset=0&regions=AS&genders=f")
            with ThreadPoolExecutor(max_workers=3) as ex:
                batches = list(ex.map(self._cb_rooms, params))
            rooms, seen = [], set()
            for batch in batches:
                for room in batch:
                    u = room.get("username") or ""
                    if u and u not in seen:
                        seen.add(u); rooms.append(room)
            rooms = [r for r in rooms
                     if "chinese" in " ".join(str(x) for x in (r.get("tags") or [])).lower()
                     or "china" in " ".join(str(x) for x in (r.get("tags") or [])).lower()
                     or (r.get("country") or "").upper() in ("CN", "TW", "HK")]
        else:
            params = "limit=90&offset=%d" % ((pg - 1) * 90)
            if kind == "asia":
                params += "&regions=AS"
            elif kind == "asia_female":
                params += "&regions=AS&genders=f"
            elif kind == "female":
                params += "&genders=f"
            elif kind == "couple":
                params += "&genders=c"
            elif kind == "trans":
                params += "&genders=t"
            rooms = self._cb_rooms(params)
        items = []
        for room in rooms:
            if room.get("current_show") != "public" or room.get("has_password"):
                continue
            user = room.get("username") or ""
            if not user:
                continue
            subject = re.sub(r"\s+", " ", room.get("room_subject") or "").strip()
            items.append({"vod_id": "cb|%s" % user,
                          "vod_name": user + (" · " + subject if subject else ""),
                          "_pic_raw": room.get("img") or "",
                          "vod_remarks": "Chaturbate直播 %s人" % (room.get("num_users") or 0)})
        return items
    def _cb_play(self, user):
        for host in ("chaturbate.com", "chaturbate.global"):
            r = self._get("https://%s/get_edge_hls_url_ajax/" % host,
                          "https://%s/%s/" % (host, user), timeout=6,
                          headers={"X-Requested-With": "XMLHttpRequest"},
                          data={"room_slug": user})
            try:
                url = json.loads(r.text).get("url") or ""
            except Exception:
                url = ""
            if url and ".m3u8" in url:
                proxy = self._proxy_base()
                sep = "&" if "?" in proxy else "?"
                return "%s%surl=%s&type=cb" % (
                    proxy, sep, quote(base64.b64encode(url.encode()).decode()))
        return ""
    def _cb_filter_master(self, master_url, text):
        lines = (text or "").splitlines()
        variants = []
        for i, line in enumerate(lines):
            if line.startswith("#EXT-X-STREAM-INF"):
                m = re.search(r"RESOLUTION=(\d+)x(\d+)", line)
                height = min(int(m.group(1)), int(m.group(2))) if m else 0
                for j in range(i + 1, min(i + 3, len(lines))):
                    u = lines[j].strip()
                    if u and not u.startswith("#"):
                        variants.append((height, line, urljoin(master_url, u)))
                        break
        if not variants:
            return text
        below = [v for v in variants if 0 < v[0] <= 720]
        pick = max(below) if below else min(variants)
        out = ["#EXTM3U", "#EXT-X-VERSION:6", "#EXT-X-INDEPENDENT-SEGMENTS"]
        for line in lines:
            if line.startswith("#EXT-X-MEDIA") and "TYPE=AUDIO" in line:
                out.append(re.sub(r'URI="([^"]+)"',
                                  lambda mm: 'URI="%s"' % urljoin(master_url, mm.group(1)), line))
        out.append(pick[1]); out.append(pick[2])
        return "\n".join(out) + "\n"

    # ---------- Stripchat ----------
    def _sc_models(self, offset, primary="girls"):
        uniq = "".join(random.choices(string.ascii_lowercase + string.digits, k=16))
        def one(mirror):
            url = ("%s/api/front/models?uniq=%s&limit=60&offset=%d&primaryTag=%s"
                   "&sortBy=trending&parentTag=%s" % (mirror, uniq, offset, primary, primary))
            raw = self._text(url, mirror + "/", timeout=4)
            try:
                return json.loads(raw).get("models") or []
            except Exception:
                return []
        from concurrent.futures import ThreadPoolExecutor, as_completed
        ex = ThreadPoolExecutor(max_workers=3)
        futs = [ex.submit(one, m) for m in self.SC_MIRRORS[:3]]
        try:
            for f in as_completed(futs, timeout=5):
                models = f.result() or []
                if models:
                    ex.shutdown(wait=False, cancel_futures=True)
                    return models
        except Exception:
            pass
        ex.shutdown(wait=False, cancel_futures=True)
        for mirror in self.SC_MIRRORS[3:]:
            models = one(mirror)
            if models:
                return models
        return []
    def _sc_item(self, m):
        if not isinstance(m, dict) or m.get("status") not in (None, "public"):
            return None
        uid = m.get("id") or m.get("streamName") or ""
        if not uid:
            return None
        return {"vod_id": "sc|%s" % uid, "vod_name": m.get("username") or str(uid),
                "_pic_raw": m.get("previewUrlThumbSmall") or "",
                "vod_remarks": "Stripchat直播 %s %s人" % (
                    m.get("country") or "", m.get("viewersCount") or 0)}
    def _sc_list(self, kind, pg):
        if kind in ("all", "female"):
            models = self._sc_models((pg - 1) * 60, "girls")
            return [x for x in (self._sc_item(m) for m in models) if x]
        if kind in ("couple", "trans"):
            models = self._sc_models((pg - 1) * 60,
                                     "couples" if kind == "couple" else "trans")
            return [x for x in (self._sc_item(m) for m in models) if x]
        want = {"chinese": ("cn", "tw"),
                "asia": ("cn", "tw", "jp", "kr", "vn", "th", "ph", "id", "my")}.get(kind, ())
        from concurrent.futures import ThreadPoolExecutor
        start = (pg - 1) * 240
        with ThreadPoolExecutor(max_workers=3) as ex:
            batches = list(ex.map(lambda i: self._sc_models(start + i * 60, "girls"),
                                  range(6)))
        out, seen = [], set()
        for models in batches:
            for m in models:
                if (m.get("country") or "").lower() not in want:
                    continue
                item = self._sc_item(m)
                if item and item["vod_id"] not in seen:
                    seen.add(item["vod_id"]); out.append(item)
        return out
    def _sc_play(self, uid):
        for suffix in ("com", "org", "net", "media"):
            master = "https://edge-hls.doppiocdn.%s/hls/%s/master/%s_auto.m3u8" % (
                suffix, uid, uid)
            mtext = self._text(master, "https://stripchat.com/", timeout=4)
            usable = [p for p in re.findall(r"#EXT-X-MOUFLON:PSCH:v2:([^\s]+)", mtext or "")
                      if p in self.SC_KEY_MAP]
            for pkey in usable:
                mt2 = self._text(master + "?psch=v2&pkey=" + pkey,
                                 "https://stripchat.com/", timeout=4)
                variants = []
                lines = (mt2 or "").splitlines()
                for i, line in enumerate(lines):
                    if line.startswith("#EXT-X-STREAM-INF"):
                        for j in range(i + 1, min(i + 3, len(lines))):
                            u = lines[j].strip()
                            if u and not u.startswith("#"):
                                variants.append((line, urljoin(master, u)))
                                break
                if not variants:
                    continue
                pick = next((u for _l, u in variants if "_720p" in u), "") or \
                    next((u for _l, u in variants if "_480p" in u), "") or variants[0][1]
                vtext = self._text(pick, "https://stripchat.com/", timeout=4)
                if "ADVERT" in vtext or "MOUFLON:URI" not in vtext:
                    continue
                proxy = self._proxy_base()
                sep = "&" if "?" in proxy else "?"
                return "%s%surl=%s&pkey=%s&type=sc" % (
                    proxy, sep, quote(base64.b64encode(pick.encode()).decode()), pkey)
        return ""
    @staticmethod
    def _sc_decrypt_token(token, pdkey):
        rev = token[::-1]
        rev += "=" * ((4 - len(rev) % 4) % 4)
        data = base64.b64decode(rev)
        kh = hashlib.sha256(pdkey.encode()).digest()
        return bytes(b ^ kh[i % 32] for i, b in enumerate(data)).decode()
    def _sc_rewrite(self, text, pdkey):
        out = []
        for line in (text or "").splitlines():
            if line.startswith("#EXT-X-MOUFLON:URI:"):
                uri = line[len("#EXT-X-MOUFLON:URI:"):]
                m = re.search(r"_(\d+)_([^_]+)_(\d+)", uri)
                if m:
                    try:
                        plain = self._sc_decrypt_token(m.group(2), pdkey)
                        uri = uri.replace("_" + m.group(2) + "_", "_" + plain + "_")
                    except Exception:
                        pass
                out.append(uri)
            elif line.startswith("#EXT-X-MOUFLON") or line.strip().endswith("/media.mp4"):
                continue
            else:
                out.append(line)
        return "\n".join(out) + "\n"

    # ---------- Bongacams ----------
    def _bonga_list(self, kind, pg):
        import requests
        path = "" if kind == "all" else kind
        def fetch():
            s = requests.Session()
            s.get("https://bongacams2.com/", headers={"User-Agent": self.DUA}, timeout=8)
            url = "https://en.bongacams2.com/%s?page=%d" % (path, pg) if path else \
                "https://en.bongacams2.com/?page=%d" % pg
            r = s.get(url, headers={"User-Agent": self.DUA}, timeout=8)
            return r.text if r.status_code == 200 else ""
        html = self._cached("bonga-html:%s:%d" % (kind, pg), 45, fetch) or ""
        items = []
        for name, esid, vq, gender, img in re.findall(
                r'data-chathost="([^"]+)" data-name="[^"]*" data-esid="([^"]+)" '
                r'data-vq="([^"]*)" data-gender="([^"]*)".*?<img src="([^"]+)"',
                html, re.S):
            items.append({"vod_id": "bonga|%s|%s" % (name, esid), "vod_name": name,
                          "_pic_raw": ("https:" + img) if img.startswith("//") else img,
                          "vod_remarks": "Bongacams直播 %s" % vq})
        return items

    # ---------- MyFreeCams ----------
    def _mfc_list(self, kind, pg):
        def fetch():
            url = "https://share.myfreecams.com/models/live"
            if kind in ("new", "active"):
                url += "?by=" + kind
            return self._text(url, "https://share.myfreecams.com/", ua=self.DUA, timeout=10)
        html = self._cached("mfc-html:" + kind, 60, fetch) or ""
        boxes = re.findall(
            r'data-id="(\d+)"[^>]*data-score="(\d+)" data-server-type="([^"]+)" '
            r'data-server-id="(\d+)" data-snap-url="([^"]+)"[^>]*data-username="([^"]+)"',
            html)
        start = (pg - 1) * 30
        items = []
        for uid, score, stype, sid, snap, name in boxes[start:start + 60]:
            items.append({"vod_id": "mfc|%s|%s|%s" % (uid, stype, sid),
                          "vod_name": name,
                          "_pic_raw": snap.replace("341x192", "853x480"),
                          "vod_remarks": "MyFreeCams直播"})
        return items

    # ---------- XloveCam ----------
    def _xlove_list(self, kind, pg):
        if pg > 1:
            return []
        path = {"all": "/en/", "girls": "/en/models/girls/",
                "couples": "/en/models/couples/", "trans": "/en/models/trans/"}.get(kind, "/en/")
        html = self._text("https://www.xlovecam.com" + path,
                          "https://www.xlovecam.com/", ua=self.DUA, timeout=8)
        items, seen = [], set()
        for nick, hls, img in re.findall(
                r'"nickname":"([^"]+)".*?"hlsPlaylist":"([^"]+)".*?"liveImg":"([^"]+)"',
                html, re.S):
            if nick in seen:
                continue
            seen.add(nick)
            hls = hls.replace("\\/", "/")
            img = img.replace("\\/", "/")
            if img.startswith("//"):
                img = "https:" + img
            items.append({"vod_id": "xlove|%s" % quote(hls, safe=""),
                          "vod_name": nick, "_pic_raw": img,
                          "vod_remarks": "XloveCam直播"})
        return items

    # ---------- Dreamcam ----------
    def _dream_list(self, kind, pg):
        offset = (pg - 1) * 60
        url = ("https://bss.dreamcamtrue.com/api/clients/v1/broadcasts"
               "?partnerId=dreamcam_oauth2&limit=60&offset=%d&show-offline=false"
               "&stream-types=video2D,video3D&include-tags=false"
               "&include-tip-menu=false&include-favorites=false" % offset)
        if kind == "girls":
            url += "&tag-categories=girls"
        raw = self._text(url, "https://dreamcam.com/", ua=self.DUA, timeout=8)
        try:
            page_items = json.loads(raw).get("pageItems") or []
        except Exception:
            page_items = []
        items = []
        for m in page_items:
            if m.get("broadcastStatus") != "public":
                continue
            stream = ""
            for st in m.get("streams") or []:
                if st.get("streamType") == "video2D" and st.get("url"):
                    stream = st["url"]
                    break
            if not stream:
                continue
            pic = ((m.get("thumbnailsUrl") or {}).get("preview2D")
                   or m.get("modelLivePhotoUrl") or m.get("modelProfilePhotoUrl") or "")
            items.append({"vod_id": "dream|%s" % quote(stream, safe=""),
                          "vod_name": m.get("modelNickname") or "Dreamcam",
                          "_pic_raw": pic,
                          "vod_remarks": "Dreamcam直播 %s人" % (m.get("broadcastMembersCount") or 0)})
        return items

    # ---------- Cams.com ----------
    def _cams_list(self, kind, pg):
        def fetch():
            html = self._text("https://cams.com/", "https://cams.com/",
                              ua=self.DUA, timeout=8)
            m = re.search(r'id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
            if not m:
                return []
            try:
                d = json.loads(m.group(1))
                won = d["props"]["pageProps"]["initialData"]["wonStore"]["compressedWonResponse"]
            except Exception:
                return []
            idx = {k: i for i, k in enumerate(won.get("mapping") or [])}
            out = []
            for row in won.get("models") or []:
                try:
                    out.append({"name": row[idx["screen_name"]],
                                "gender": row[idx["gender"]],
                                "chat_type": str(row[idx["chat_type"]])})
                except Exception:
                    continue
            return out
        models = self._cached("cams-models", 60, fetch) or []
        want = {"female": "F", "trans": "TS"}.get(kind)
        items = []
        for m in models:
            if m["chat_type"] != "1":
                continue
            if want and m["gender"] != want:
                continue
            name = m["name"]; low = name.lower()
            pic = ("https://images3.streamray.com/images/streamray/won/jpg/%s/%s/%s_640.jpg?%d"
                   % (low[0], low[-1], low, int(time.time())))
            items.append({"vod_id": "cams|%s" % low, "vod_name": name,
                          "_pic_raw": pic, "vod_remarks": "Cams直播"})
        start = (pg - 1) * 30
        return items[start:start + 60]

    # ---------- Flirt4Free ----------
    def _f4f_list(self, kind, pg):
        def fetch():
            raw = self._text("https://www.flirt4free.com/?tpl=index2&model=json",
                             "https://www.flirt4free.com/", ua=self.DUA, timeout=10)
            out = []
            for chunk in re.split(r'\},\{"hsas_badge"', raw):
                def field(k):
                    m = re.search(r'"%s":"([^"]*)"' % k, chunk)
                    return m.group(1) if m else ""
                if field("room_status") != "In Open":
                    continue
                mid = field("model_id")
                if not mid:
                    continue
                out.append({"id": mid, "name": field("display") or field("model_name"),
                            "cat": field("category_name"), "cat2": field("category_name_2"),
                            "img": field("sample_image_id")})
            return out
        models = self._cached("f4f-models", 60, fetch) or []
        items = []
        for m in models:
            if kind != "all" and kind not in (m["cat"], m["cat2"]):
                continue
            pic = ("https://cdn5.vscdns.com/images/models/samples/%s.jpg" % m["img"]
                   if m["img"] else "")
            items.append({"vod_id": "f4f|%s" % m["id"], "vod_name": m["name"],
                          "_pic_raw": pic,
                          "vod_remarks": "Flirt4Free直播 %s" % m["cat"]})
        start = (pg - 1) * 30
        return items[start:start + 60]

    # ---------- Jerkmate ----------
    def _jm_list(self, kind, pg):
        if pg > 1:
            return []
        html = self._text("https://jerkmate.com/cams/" + kind,
                          "https://jerkmate.com/", ua=self.DUA, timeout=8)
        items, seen = [], set()
        for snap, name in re.findall(
                r'"liveSnapshotURL":"https:\\u002F\\u002Fimagetransform\.icfcdn\.com'
                r'\\u002Fsnapshot\\u002F([A-Za-z0-9_]+\.webp)","name":"([^"]+)"'
                r'[^}]*?"status":"freechat"', html):
            if name in seen:
                continue
            seen.add(name)
            items.append({"vod_id": "jm|%s" % name, "vod_name": name,
                          "_pic_raw": "https://imagetransform.icfcdn.com/snapshot/" + snap,
                          "vod_remarks": "Jerkmate直播"})
        return items
    def _jm_play(self, name):
        raw = self._text("https://manifest-server.naiadsystems.com/live/s:%s.json" % quote(name),
                         "https://jerkmate.com/", ua=self.DUA, timeout=6)
        try:
            return json.loads(raw)["formats"]["mp4-hls"]["manifest"]
        except Exception:
            return ""

    # ---------- 详情/播放/搜索 ----------
    def detailContent(self, ids):
        vod_id = ids[0] if ids else ""
        site = vod_id.split("|")[0]
        name = vod_id.split("|")[1] if "|" in vod_id else vod_id
        if site in ("xlove", "dream"):
            name = self.SITE_NAME.get(site, site) + "直播"
        return {"list": [{"vod_id": vod_id, "vod_name": name, "vod_pic": "",
                          "vod_remarks": "直播中", "vod_content": "免费直播，点击播放",
                          "vod_play_from": "直播",
                          "vod_play_url": "直播播放$%s" % vod_id}]}
    def playerContent(self, flag, id, vipFlags):
        parts = (id or "").split("|")
        site = parts[0] if parts else ""
        url, referer = "", None
        try:
            if site == "cb":
                url = self._cb_play(parts[1]); referer = "https://chaturbate.com/"
            elif site == "sc":
                url = self._sc_play(parts[1]); referer = "https://stripchat.com/"
            elif site == "bonga":
                url = "https://%s.bcvcdn.com/hls/stream_%s/playlist.m3u8" % (parts[2], parts[1])
            elif site == "mfc":
                a = "a_" if parts[2] == "wzobs" else ""
                url = ("https://video%s.myfreecams.com/NxServer/ngrp:mfc_%s%d.f4v_mobile/playlist.m3u8"
                       % (parts[3], a, 100000000 + int(parts[1])))
            elif site == "xlove":
                url = unquote(parts[1]); referer = "https://www.xlovecam.com/"
            elif site == "dream":
                url = unquote(parts[1]); referer = "https://dreamcam.com/"
            elif site == "cams":
                url = "https://camshls.cams.com/cdn-%s.m3u8" % parts[1]
            elif site == "f4f":
                url = ("https://hls.vscdns.com/manifest.m3u8?key=nil&provider=cdn5&model_id=%s"
                       % parts[1])
                referer = "https://www.flirt4free.com/"
            elif site == "jm":
                url = self._jm_play(parts[1]); referer = "https://jerkmate.com/"
        except Exception:
            url = ""
        header = {"User-Agent": self.UA}
        if referer:
            header["Referer"] = referer
        return {"parse": 0, "url": url, "header": header}
    def searchContent(self, key, quick, pg="1"):
        key = (key or "").strip().lower()
        if not key:
            return {"list": []}
        from concurrent.futures import ThreadPoolExecutor
        tids = ["cb|female", "sc|all", "bonga|female", "mfc|top", "xlove|girls",
                "dream|girls", "cams|female", "f4f|all", "jm|girl"]
        with ThreadPoolExecutor(max_workers=5) as ex:
            batches = list(ex.map(lambda t: self._list(t, 1), tids))
        out = []
        for batch in batches:
            for v in batch:
                if key in (v.get("vod_name") or "").lower():
                    out.append(v)
        self._prefetch_pics(out[:30])
        return {"list": self._out(out[:30])}
    def localProxy(self, param):
        try:
            if isinstance(param, str):
                from urllib.parse import parse_qs
                param = {k: v[0] for k, v in parse_qs(param).items()}
            param = param or {}
            url = base64.b64decode(param.get("url") or "").decode()
            if param.get("type") == "pic":
                return self._pic_fetch(url)
            if param.get("type") == "cb":
                text = self._text(url, "https://chaturbate.com/", timeout=5)
                if "#EXT-X-STREAM-INF" not in (text or ""):
                    return [502, "text/plain", "cb offline"]
                return [200, "application/vnd.apple.mpegurl",
                        self._cb_filter_master(url, text)]
            if param.get("type") == "sc":
                pdkey = self.SC_KEY_MAP.get(param.get("pkey") or "")
                if not url or not pdkey:
                    return [502, "text/plain", "bad param"]
                text = self._text(url, "https://stripchat.com/", timeout=5)
                if "ADVERT" in text or "MOUFLON:URI" not in text:
                    return [502, "text/plain", "advert/offline"]
                return [200, "application/vnd.apple.mpegurl",
                        self._sc_rewrite(text, pdkey)]
            return [502, "text/plain", "bad type"]
        except Exception:
            return [502, "text/plain", "proxy error"]
