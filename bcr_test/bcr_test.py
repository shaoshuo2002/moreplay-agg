# -*- coding: utf-8 -*-
# BestCamRips 单独测试源 bcr_test (2027-01-01)：只测老板手机能不能放，不进鲍鱼聚合tv主源
# 播放：py 在手机上直接请求网盘(Dood pass_md5 / Mixdrop 解包)拿直链；失败交壳子嗅探(parse=1)
import sys, json, re, time, random, string, html
sys.path.append("..")
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider(object):
        pass
import requests

HOST = "https://bestcamrips.com"
UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1"
FIXED = json.loads(r"""{"cn_dood":[["/watch/202509yoyo/202509yoyoStripchat69position-ahegao-asian2026-01-11BestCamRipscom-335341","202509yoyo Stripchat Cam Show — 11.01.2026 14:04","https://ticdn.net/splash/7uwqfbdo19qkqw8b.jpg",5503,[["dood","https://dood.to/d/s80x4b34ifjo"]]],["/watch/202509yoyo/202509yoyoStripchat69position-ahegao-asian2026-01-04BestCamRipscom-335369","202509yoyo Stripchat Cam Show — 04.01.2026 09:19","https://ticdn.net/splash/yvvjduv2qlxlr2ig.jpg",4587,[["dood","https://dood.to/d/tvdp0mqhg221"]]],["/watch/202509yoyo/202509yoyoStripchat69position-ahegao-asian2026-01-12BestCamRipscom-335337","202509yoyo Stripchat Cam Show — 12.01.2026 08:58","https://ticdn.net/splash/dc6hj59lu9ow3mza.jpg",4489,[["dood","https://dood.to/d/khjvj8xbq2dn"]]],["/watch/zhdhdbdkx/zhdhdbdkxStripchatahegao-asian-asianblowjob2026-01-23BestCamRipscom-71379","zhdhdbdkx Stripchat Cam Show — 23.01.2026 19:23","https://a-delivery48.mxcontent.net/thumbs/xwqdxp4ot83eo6.jpg",4225,[["dood","https://dood.to/d/k9r0vyl573md"],["xporn","https://xpornium.net/embed/25vyg1yzcp3lqn"],["mixdrop","https://mixdrop.top/e/xwqdxp4ot83eo6"]]],["/watch/zhdhdbdkx/zhdhdbdkxStripchatahegao-asian-asianblowjob2026-02-13BestCamRipscom-71378","zhdhdbdkx Stripchat Cam Show — 13.02.2026 16:48","https://a-delivery30.mxcontent.net/thumbs/dkd9m46ktd4r39.jpg",3562,[["dood","https://dood.to/d/tcxdq3aardpm"],["xporn","https://xpornium.net/embed/25vyg1yzcedvvk"],["mixdrop","https://mixdrop.top/e/dkd9m46ktd4r39"],["streamtape","https://streamtape.com/v/ZwlMaGvwBKtBg0"]]],["/watch/zhaomosheng125216/zhaomosheng125216Stripchatasian-asianhandjob-asianjerkoffinstruction2025-12-24BestCamRipscom-71371","zhaomosheng125216 Stripchat Cam Show — 24.12.2025 02:46","https://a-delivery34.mxcontent.net/thumbs/l7qo4g1lf9n8m9.jpg",2749,[["dood","https://dood.to/d/9nguoqmhu7sm"],["mixdrop","https://mixdrop.top/e/l7qo4g1lf9n8m9"]]],["/watch/zhaomosheng125216/zhaomosheng125216Stripchatasian-asianhandjob-asianjerkoffinstruction2025-12-22BestCamRipscom-71374","zhaomosheng125216 Stripchat Cam Show — 22.12.2025 02:48","https://a-delivery27.mxcontent.net/thumbs/q19o0g3qtrodxe.jpg",2519,[["dood","https://dood.to/d/prtxv4772qcu"],["xporn","https://xpornium.net/embed/94v17918uvr9kr"],["mixdrop","https://mixdrop.top/e/q19o0g3qtrodxe"]]],["/watch/xiao-lin/xiao-linStripchatasian-asianyoung-best2025-12-24BestCamRipscom-68479","xiao-lin Stripchat Cam Show — 24.12.2025 15:50","https://thumbcdn.com/splash/2mx8iz8ki4srw5s3.jpg",2332,[["dood","https://dood.to/d/9erxrr4sxorn"],["xporn","https://xpornium.net/embed/zmrp1wz5cppedrk"]]],["/watch/zhaomosheng125216/zhaomosheng125216Stripchatasian-asianhandjob-asianjerkoffinstruction2025-12-25BestCamRipscom-71370","zhaomosheng125216 Stripchat Cam Show — 25.12.2025 04:30","https://a-delivery50.mxcontent.net/thumbs/7kpmzg7ma0jnlj.jpg",1863,[["dood","https://dood.to/d/sch3quedw9k7"],["mixdrop","https://mixdrop.top/e/7kpmzg7ma0jnlj"]]],["/watch/xiaotanbaby/xiaotanbabyStripchatahegao-anal-analasian2025-12-24BestCamRipscom-68529","xiaotanbaby Stripchat Cam Show — 24.12.2025 22:28","https://thumbcdn.com/splash/sw7zn5z2yvnb61v4.jpg",1773,[["dood","https://dood.to/d/hwzxhe74cf39"],["xporn","https://xpornium.net/embed/32d84r98aglq4e8"]]]],"mixdrop":[["/watch/heejoo_k/heejoo_kStripchat69position-asian-asstomouth2025-12-30BestCamRipscom-24076","heejoo_k Stripchat Cam Show — 30.12.2025 11:45","https://a-delivery28.mxcontent.net/thumbs/gjk30wmjukv967.jpg",2500,[["mixdrop","https://mixdrop.top/e/gjk30wmjukv967"]]],["/watch/fiebie-licious/dcv-stripchat-fiebie-licious-116624","Fiebie_licious_ Stripchat Cam Show — 23.09.2026 08:53","https://bestcamrips.com/uploads/thumbs/486/397486.jpg",1435,[["mixdrop","https://mxdrop.sx/e/q1ljdn7wt4xgo1"]]],["/watch/charming_ritta/dcv-stripchat-charming-ritta-116505","Charming_Ritta Stripchat Cam Show — 23.09.2026 10:52","https://bestcamrips.com/uploads/thumbs/367/397367.jpg",1437,[["mixdrop","https://mxdrop.sx/e/1nveor7lc3eo6n"]]],["/watch/charming_ritta/dcv-stripchat-charming-ritta-116455","Charming_Ritta Stripchat Cam Show — 23.09.2026 11:44","https://bestcamrips.com/uploads/thumbs/317/397317.jpg",916,[["mixdrop","https://mxdrop.sx/e/z1pnj6npukp8wr"]]],["/watch/secretly_masturbating/dcv-stripchat-secretly-masturbating-116444","secretly_masturbating Stripchat Cam Show — 23.09.2026","https://bestcamrips.com/uploads/thumbs/305/397305.jpg",1440,[["mixdrop","https://mxdrop.sx/e/z1pnj6nxckle61"]]],["/watch/mia-lou05/dcv-stripchat-mia-lou05-76501","Mia_lou05 Stripchat Cam Show — 09.09.2026 00:15","https://bestcamrips.com/uploads/thumbs/534/293534.jpg",1435,[["mixdrop","https://mxdrop.sx/e/pjkgpqo1hz7goe"]]],["/watch/crazy-love-sex/dcv-stripchat-crazy-love-sex-76426","Crazy_love_sex_ Stripchat Cam Show — 09.09.2026 01:45","https://bestcamrips.com/uploads/thumbs/476/293476.jpg",948,[["mixdrop","https://mxdrop.sx/e/4dn6pzlksqlkned"]]],["/watch/bellelouisevp/dcv-stripchat-bellelouisevp-76433","bellelouisevp Stripchat Cam Show — 09.09.2026 01:33","https://bestcamrips.com/uploads/thumbs/466/293466.jpg",922,[["mixdrop","https://mxdrop.sx/e/pjkgpqxmfqqoq4"]]],["/watch/__amcutefatima/__amcutefatimaStripchat2026-05-15BestCamRipscom-321249","__amcutefatima Stripchat Cam Show — 15.05.2026 23:40","https://o230m5y6z.mxcontent.net/thumbs/pj4jwwkkhg7dvgw.jpg",1120,[["mixdrop","https://mxdrop.sx/e/pj4jwwkkhg7dvgw"]]]]}""")
DOOD_HOSTS = ["dood.to", "d000d.com", "ds2play.com", "myvidplay.com"]
BAD = re.compile(r"(?i)(school|student|teen|young|loli|leak|hidden|spy|voyeur|1[0-7]\s*岁|\d+\s*yo\b|学生|萝莉|偷拍|泄露|未成年)")
LIVE = {"cn_live": ("/tag/chinese", 3), "kr_live": ("/tag/korean", 3)}


def _cf(t):
    return ("Just a moment" in t) or ("challenge-platform" in t) or ("cf-turnstile" in t) or ("Attention Required" in t)


def _mm(s):
    s = int(s or 0)
    return "%d:%02d:%02d" % (s // 3600, s % 3600 // 60, s % 60) if s >= 3600 else "%d:%02d" % (s // 60, s % 60)


class Spider(BaseSpider):
    def getName(self):
        return "BestCamRips测试"

    def init(self, extend=""):
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": UA})

    def _get(self, url, **kw):
        if not hasattr(self, "s"):
            self.init()
        kw.setdefault("timeout", 15)
        return self.s.get(url, **kw)

    def homeContent(self, filter):
        return {"class": [
            {"type_id": "cn_dood", "type_name": "中国·Dood线(10部)"},
            {"type_id": "mixdrop", "type_name": "Mixdrop活线(ST9+韩1)"},
            {"type_id": "cn_live", "type_name": "中国·实时(官网1-3页)"},
            {"type_id": "kr_live", "type_name": "韩国·实时(官网1-3页)"},
        ]}

    def homeVideoContent(self):
        return {"list": self._fixed("cn_dood")[:6] + self._fixed("mixdrop")[:2]}

    def _fixed(self, k):
        out = []
        for u, t, pic, dur, lines in FIXED.get(k, []):
            line = "Dood" if k == "cn_dood" else "Mixdrop"
            out.append({"vod_id": "F|" + k + "|" + u, "vod_name": "[%s] %s" % (line, t), "vod_pic": pic,
                        "vod_remarks": _mm(dur) + " " + line})
        return out

    def _live(self, path, pg):
        url = HOST + path + ("" if str(pg) == "1" else "?page=%s" % pg)
        h = self._get(url).text
        out = []
        for m in re.finditer(r'<a class="relative block aspect-video[^"]*" href="(/watch/[^"]+)"><img src="([^"]*)" alt="([^"]*)"(.*?)</a>', h, re.S):
            u, pic, alt, rest = m.groups()
            plat = re.search(r'capitalize[^>]*>([^<]+)<', rest)
            dur = re.search(r'tabular-nums[^>]*>([^<]+)<', rest)
            name = u.split("/")[2]
            t = html.unescape(alt)
            if BAD.search(name + " " + t):
                continue
            out.append({"vod_id": "L|" + u, "vod_name": "%s %s" % (name, t[:40]), "vod_pic": pic,
                        "vod_remarks": "%s %s" % (dur.group(1) if dur else "", plat.group(1) if plat else "")})
        return out

    def categoryContent(self, tid, pg, filter, extend):
        if tid in LIVE:
            path, n = LIVE[tid]
            if int(pg) > n:
                return {"list": [], "page": int(pg), "pagecount": n}
            try:
                lst = self._live(path, pg)
            except Exception:
                lst = []
            return {"list": lst, "page": int(pg), "pagecount": n, "limit": 24, "total": 24 * n}
        return {"list": self._fixed(tid) if str(pg) == "1" else [], "page": int(pg), "pagecount": 1}

    def _lines_of(self, u):
        h = self._get(HOST + u).text
        m = re.search(r'videoUrls\\":(\{.*?\})', h)
        lines = []
        if m:
            try:
                lines = list(json.loads(m.group(1).replace('\\"', '"')).items())
            except Exception:
                lines = re.findall(r'\\"(\w+)\\":\\"(https[^\\]+)', m.group(1))
        t = re.search(r'og:title" content="([^"]+)', h)
        im = re.search(r'og:image" content="([^"]+)', h)
        return lines, (html.unescape(t.group(1)) if t else u.split("/")[2]), (im.group(1) if im else "")

    def detailContent(self, ids):
        vid = ids[0]
        if vid.startswith("F|"):
            _, k, u = vid.split("|", 2)
            row = [x for x in FIXED[k] if x[0] == u][0]
            lines, title, pic = row[4], row[1], row[2]
        else:
            u = vid[2:]
            lines, title, pic = self._lines_of(u)
        order = {"dood": 0, "mixdrop": 1, "streamtape": 2, "xporn": 3}
        lines = sorted([(k, v) for k, v in lines if k in ("dood", "mixdrop")], key=lambda x: order.get(x[0], 9))
        froms, urls = [], []
        for k, v in lines:
            froms.append({"dood": "Dood线", "mixdrop": "Mixdrop线"}[k])
            urls.append("整场播放$" + k + "@" + v)
        if not froms:
            froms, urls = ["无可用线路"], ["此片只剩已删网盘$none@"]
        return {"list": [{"vod_id": vid, "vod_name": title, "vod_pic": pic,
                          "vod_content": "BestCamRips测试：Dood线=手机直连拿直链，失败转嗅探；Mixdrop线同理。弹验证/黑屏请告诉千问是哪条线。",
                          "vod_play_from": "$$$".join(froms), "vod_play_url": "$$$".join(urls)}]}

    def searchContent(self, key, quick, pg="1"):
        return {"list": []}

    def _dood(self, url):
        m = re.search(r"/[ed]/(\w+)", url)
        if not m:
            return None, url
        vid = m.group(1)
        last = "https://dood.to/e/" + vid
        for h in DOOD_HOSTS:
            e = "https://%s/e/%s" % (h, vid)
            try:
                r = self._get(e, headers={"Referer": HOST + "/"}, timeout=10)
            except Exception:
                continue
            last = r.url
            if _cf(r.text):
                continue
            pm = re.search(r"(/pass_md5/[^'\"]+)", r.text)
            if not pm:
                continue
            base_host = re.match(r"https?://[^/]+", r.url).group(0)
            try:
                b = self._get(base_host + pm.group(1), headers={"Referer": r.url}, timeout=10).text.strip()
            except Exception:
                continue
            if not b.startswith("http"):
                continue
            tok = pm.group(1).rstrip("/").split("/")[-1]
            rnd = "".join(random.choice(string.ascii_letters + string.digits) for _ in range(10))
            return {"parse": 0, "url": b + rnd + "?token=" + tok + "&expiry=" + str(int(time.time() * 1000)),
                    "header": {"User-Agent": UA, "Referer": base_host + "/"}}, last
        return None, last

    def _unpack(self, src):
        m = re.search(r"}\('(.*)',\s*(\d+),\s*(\d+),\s*'(.*?)'\.split\('\|'\)", src, re.S)
        if not m:
            return ""
        p, a, c, k = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4).split("|")
        d = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

        def e(n):
            return (e(n // a) if n >= a else "") + d[n % a]
        for i in range(c - 1, -1, -1):
            if i < len(k) and k[i]:
                p = re.sub(r"\b" + e(i) + r"\b", k[i], p)
        return p

    def _mixdrop(self, url):
        url = url.replace("/f/", "/e/")
        try:
            r = self._get(url, headers={"Referer": HOST + "/"}, timeout=12)
        except Exception:
            return None, url
        if _cf(r.text):
            return None, r.url
        w = re.search(r'wurl\s*=\s*"([^"]+)"', self._unpack(r.text))
        if not w:
            return None, r.url
        v = w.group(1)
        if v.startswith("//"):
            v = "https:" + v
        origin = re.match(r"https?://[^/]+", r.url).group(0)
        return {"parse": 0, "url": v, "header": {"User-Agent": UA, "Referer": origin + "/", "Origin": origin}}, r.url

    def playerContent(self, flag, id, vipFlags):
        k, _, url = id.partition("@")
        res, embed = None, url
        try:
            if k == "dood":
                res, embed = self._dood(url)
            elif k == "mixdrop":
                res, embed = self._mixdrop(url)
        except Exception:
            res = None
        if res:
            return res
        if not embed:
            return {"parse": 0, "url": ""}
        return {"parse": 1, "jx": 0, "url": embed, "header": {"User-Agent": UA, "Referer": HOST + "/"}}

    def localProxy(self, param):
        return [404, "text/plain", ""]
