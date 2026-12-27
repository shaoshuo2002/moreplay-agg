#!/usr/bin/python
# -*- coding: utf-8 -*-
# TVBox / 影视壳子 Python 源：鲍鱼影视1080p极速版（真站优先）
# 极速版：连接复用+分类/搜索/首页缓存+搜索限时返回；修空分类、翻页重复、封面缺失、播放解码、搜索接口
import html as html_lib
import re
import sys
from urllib.parse import quote


sys.path.append("..")
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider(object):
        def fetch(self, url, headers=None, **kw):
            import urllib.request
            req = urllib.request.Request(url, headers=headers or {})
            with urllib.request.urlopen(req, timeout=2) as r:
                class R(object):
                    pass
                o = R()
                o.text = r.read().decode("utf-8", "ignore")
                o.content = o.text.encode()
                return o
        def log(self, *a):
            print(*a)


class Spider(BaseSpider):
    HOST = "https://teenxy.com"
    HEADERS = {
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
        "Referer": "https://teenxy.com/",
    }
    CATS = [
        ("xv|chinese influencer", "中国网红"),
        ("xv|tanhua chinese", "探花"),
        ("xv|chinese camgirl", "糖心Vlog"),
        ("xv|chinese model", "天美"),
        ("xv|chinese model pink", "蜜桃"),
        ("xv|chinese", "91制片厂"),
        ("teenxy|search/Nikia", "TEENXY·Nikia"),
        ("teenxy|asian-porn", "TEENXY·亚洲"),
        ("teenxy|russian-porno", "TEENXY·俄罗斯"),
        ("teenxy|couple", "TEENXY·双人"),
        ("teenxy|lesbians", "TEENXY·女同"),
        ("teenxy|beautiful", "TEENXY"),
        ("teenxy|search/blonde%20beautiful", "TEENXY·金发美女"),
        ("teenxy|search/brunette%20beautiful", "TEENXY·黑发美女"),
        ("teenxy|search/WOWGIRLS", "TEENXY·WOWGIRLS高画质"),
        ("teenxy|search/MetArt", "TEENXY·MetArt高画质"),
        ("teenxy|search/SexArt", "TEENXY·SexArt高画质"),
        ("teenxy|search/Hegre", "TEENXY·Hegre"),
        ("xv|femjoy", "XVideos·Femjoy"),
        ("xv|playboy", "XVideos·Playboy"),
        ("teenxy|search/Vixen", "TEENXY·Vixen"),
        ("teenxy|search/X-Art", "TEENXY·X-Art"),
        ("teenxy|search/Joymii", "TEENXY·Joymii"),
        ("teenxy|search/EternalDesire", "TEENXY·Eternal"),
        ("teenxy|search/21Naturals", "TEENXY·21Naturals"),
        ("teenxy|search/Bellesa", "TEENXY·Bellesa"),
        ("teenxy|search/Nubiles", "TEENXY·Nubiles"),
        ("teenxy|search/StasyQ", "TEENXY·StasyQ"),
        ("teenxy|search/Errotica", "TEENXY·Errotica"),
        ("teenxy|search/ALSScan", "TEENXY·ALSScan"),
        ("teenxy|search/Watch4Beauty", "TEENXY·Watch4Beauty"),
        ("teenxy|search/masturbation", "TEENXY·自慰"),
        ("teenxy|search/Twistys", "TEENXY·Twistys"),
        ("teenxy|search/Dorcel", "TEENXY·Dorcel"),
        ("teenxy|search/Scoreland", "TEENXY·Scoreland"),
        ("teenxy|search/Brazzers", "TEENXY·Brazzers"),
        ("teenxy|search/Tushy", "TEENXY·Tushy"),
        ("teenxy|search/Blacked", "TEENXY·Blacked"),
        ("teenxy|search/Mofos", "TEENXY·Mofos"),
        ("teenxy|search/blonde", "TEENXY·金发"),
        ("teenxy|search/brunette", "TEENXY·黑发"),
        ("xv|mpl studios", "XVideos·MPL"),
        ("xv|pink pussy hd", "XVideos"),
        ("xv|ftm", "XVideos·男生带逼"),
        ("xv|korean", "XVideos·韩国"),
        ("xv|japanese", "XVideos·日本"),
        ("xv|thai", "XVideos·泰国"),
        ("xv|vietnamese", "XVideos·越南"),
        ("xv|indian", "XVideos·印度"),
        ("xv|ukrainian", "XVideos·乌克兰"),
        ("xv|american", "XVideos·美国"),
        ("xv|british", "XVideos·英国"),
        ("xv|french", "XVideos·法国"),
        ("xv|german", "XVideos·德国"),
        ("xv|italian", "XVideos·意大利"),
        ("xv|spanish", "XVideos·西班牙"),
        ("xv|brazilian", "XVideos·巴西"),
        ("xv|latina", "XVideos·拉丁"),
        ("xv|arab", "XVideos·阿拉伯"),
        ("xv|turkish", "XVideos·土耳其"),
        ("xv|canadian", "XVideos·加拿大"),
        ("xv|australian", "XVideos·澳大利亚"),
        ("xv|polish", "XVideos·波兰"),
        ("xv|czech", "XVideos·捷克"),
        ("xv|hungarian", "XVideos·匈牙利"),
        ("xv|romanian", "XVideos·罗马尼亚"),
        ("xv|bulgarian", "XVideos·保加利亚"),
        ("xv|greek", "XVideos·希腊"),
        ("xv|portuguese", "XVideos·葡萄牙"),
        ("xv|dutch", "XVideos·荷兰"),
        ("xv|swedish", "XVideos·瑞典"),
        ("xv|norwegian", "XVideos·挪威"),
        ("xv|danish", "XVideos·丹麦"),
        ("xv|finnish", "XVideos·芬兰"),
        ("xv|mexican", "XVideos·墨西哥"),
        ("xv|colombian", "XVideos·哥伦比亚"),
        ("xv|argentinian", "XVideos·阿根廷"),
        ("xv|chilean", "XVideos·智利"),
        ("xv|peruvian", "XVideos·秘鲁"),
        ("xv|filipina", "XVideos·菲律宾"),
        ("xv|indonesian", "XVideos·印尼"),
        ("xv|malaysian", "XVideos·马来西亚"),
        ("xv|taiwanese", "XVideos·台湾"),
        ("xv|hong kong", "XVideos·香港"),
        ("xv|asian long legs", "XVideos·亚洲大长腿"),
        ("xv|asian model", "XVideos·亚洲"),
        ("xv|home", "XVideos·最新"),
        ("xv|russian", "XVideos·俄罗斯"),
        ("xv|standing carry", "XVideos·站着面对面"),
        ("xv|standing", "XVideos·站着高难度"),
        ("ph|search/onlyfans", "Pornhub·OnlyFans"),
        ("ph|search/fansly", "Pornhub·Fansly"),
        ("xv|brazzers european", "Brazzers欧美"),
        ("xv|vixen european", "Vixen欧美"),
        ("xv|manyvids", "XVideos·网红ManyVids"),
        ("xv|jk uniform", "XVideos·JK制服"),
        ("xv|black stockings", "XVideos·黑丝"),
        ("xv|european pink pussy", "XVideos·欧洲"),
        ("xv|shemale", "XVideos·人妖"),
        ("xv|transgender", "XVideos·变性"),
        ("xv|trans man", "XVideos·变性男生"),
        ("xv|masturbation", "XVideos·自慰"),
        ("xv|futanari", "XVideos·双性人"),
        ("xv|gay", "XVideos·男同"),
        ("teenxy|search/intersex", "TEENXY·双性有鸡吧有逼"),
        ("xv|viv thomas", "XVideos·VivThomas"),
        ("xv|metart x", "XVideos·MetArtX"),
        ("xv|the life erotic", "XVideos·LifeErotic"),
        ("xv|rylsky art", "XVideos·Rylsky"),
        ("xv|chinese subtitles", "XVideos·中文字幕"),
        ("xv|pink pussy masturbation model", "XVideos·身材扣逼"),
        ("xv|digital desire", "XVideos·DigitalDesire"),
        ("xv|ftv girls", "XVideos·FTVGirls"),
        ("xv|erika lust", "XVideos·ErikaLust"),
        ("xv|slayed lesbian", "XVideos·Slayed"),
        ("xv|girlfriends films", "XVideos·Girlfriends"),
        ("xv|new sensations", "XVideos·NewSensations"),
        ("xv|elegant angel", "XVideos·ElegantAngel"),
        ("xv|xl girls", "XVideos·XLGirls"),
        ("xv|reality kings", "XVideos·RealityKings"),
        ("xv|naughty america", "XVideos·NaughtyAmerica"),
        ("xv|bang bros", "XVideos·BangBros"),
        ("xv|jules jordan", "XVideos·JulesJordan"),
        ("xv|fake taxi", "XVideos·FakeTaxi"),
        ("xv|pink pussy close up", "XVideos·特写"),
        ("xv|puffy pink pussy closeup", "XVideos·馒头特写"),
        ("xv|asian pink pussy close up", "XVideos·亚洲特写"),
        ("xv|shaved pink pussy", "XVideos·白虎"),
        ("xv|evil angel", "XVideos·EvilAngel"),
        ("xv|digital playground", "XVideos·DigitalPlayground"),
        ("xv|wicked pictures", "XVideos·Wicked"),
        ("xv|mile high", "XVideos·MileHigh"),
        ("xv|blacked raw", "XVideos·BlackedRaw"),
        ("xv|tushy raw", "XVideos·TushyRaw"),
        ("xv|adult game show", "XVideos·成人综艺"),
        ("xv|naked news", "XVideos·裸体新闻"),
        ("xv|strip game show", "XVideos·脱衣综艺"),
        ("xv|mutual masturbation", "XVideos·互相自慰"),
        ("xv|chaturbate", "XVideos·Chaturbate回放"),
        ("xv|asian camgirl goddess", "XVideos·亚洲主播女神"),
        ("xv|stripchat asian goddess", "XVideos·Stripchat回放"),
        ("xv|puffy pink", "XVideos·馒头"),
        ("xv|spankbang pink", "SpankBang"),
        ("xv|european model", "XVideos·欧美"),
        ("xv|lesbian two girls", "XVideos·女女"),
        ("xnxx|home", "XNXX·热门"),
        ("xnxx|asian", "XNXX·亚洲"),
        ("porntrex|latest-updates", "Porntrex·最新"),
        ("porntrex|categories/asian", "Porntrex·亚洲"),
        ("porntrex|search/Nikia", "Porntrex·Nikia"),
        ("porntrex|categories/shemale", "Porntrex·人妖"),
        ("ph|mv", "Pornhub·热门漂亮"),
        ("ph|asian", "Pornhub·亚洲"),
        ("xv|hq porner", "HQPorner"),
        ("xv|beeg", "Beeg"),
        ("elitebabes|new", "EliteBabes·全部最新"),
        ("elitebabes|asian", "EliteBabes·亚洲"),
        ("teenxy|search/UltraFilms", "UltraFilms"),
        ("teenxy|new", "TEENXY·全部最新"),
        ("teenxy|best", "TEENXY·热门"),
        ("teenxy|amateur-porn", "TEENXY·Amateur Porn"),
        ("teenxy|skinny", "TEENXY·Skinny"),
        ("teenxy|smalltits", "TEENXY·Smalltits"),
        ("teenxy|anal", "TEENXY·Anal"),
        ("teenxy|blowjobs", "TEENXY·Blowjobs"),
        ("teenxy|american-porn", "TEENXY·American Porn"),
        ("teenxy|ass-licking", "TEENXY·Ass Licking"),
        ("teenxy|big-beautiful-woman", "TEENXY·Big Beautiful Woman"),
        ("teenxy|bdsm", "TEENXY·Bdsm"),
        ("teenxy|babe", "TEENXY·Babe"),
        ("teenxy|bathroom", "TEENXY·Bathroom"),
        ("teenxy|beach", "TEENXY·Beach"),
        ("teenxy|best-friend", "TEENXY·Best Friend"),
        ("teenxy|big-ass", "TEENXY·Big Ass"),
        ("teenxy|big-black-cock", "TEENXY·Big Black Cock"),
        ("teenxy|big-cock", "TEENXY·Big Cock"),
        ("teenxy|bigtits", "TEENXY·Bigtits"),
        ("teenxy|big-white-cock", "TEENXY·Big White Cock"),
        ("teenxy|black-porn", "TEENXY·Black Porn"),
        ("teenxy|blonde-with-big-tits", "TEENXY·Blonde With Big Tits"),
        ("teenxy|bondage", "TEENXY·Bondage"),
        ("teenxy|brazil-porno", "TEENXY·Brazil Porno"),
        ("teenxy|british-porn", "TEENXY·British Porn"),
        ("teenxy|brunette-with-big-tits", "TEENXY·Brunette With Big Tits"),
        ("teenxy|brutal", "TEENXY·Brutal"),
        ("teenxy|bustygirls", "TEENXY·Bustygirls"),
        ("teenxy|fuck-in-car", "TEENXY·Fuck In Car"),
        ("teenxy|casting", "TEENXY·Casting"),
        ("teenxy|chubby", "TEENXY·Chubby"),
        ("teenxy|close-up", "TEENXY·Close Up"),
        ("teenxy|clothed", "TEENXY·Clothed"),
        ("teenxy|compilation", "TEENXY·Compilation"),
        ("teenxy|cosplay", "TEENXY·Cosplay"),
        ("teenxy|cougar", "TEENXY·Cougar"),
        ("teenxy|creampie", "TEENXY·Creampie"),
        ("teenxy|cuckold", "TEENXY·Cuckold"),
        ("teenxy|doggystyle", "TEENXY·Doggystyle"),
        ("teenxy|ebony", "TEENXY·Ebony"),
        ("teenxy|fetish", "TEENXY·Fetish"),
        ("teenxy|fingering", "TEENXY·Fingering"),
        ("teenxy|gangbang", "TEENXY·Gangbang"),
        ("teenxy|interracial", "TEENXY·Interracial"),
        ("teenxy|japanese-porn", "TEENXY·Japanese Porn"),
        ("teenxy|lingerie", "TEENXY·Lingerie"),
        ("teenxy|massage", "TEENXY·Massage"),
        ("teenxy|milf", "TEENXY·Milf"),
        ("teenxy|orgasm", "TEENXY·Orgasm"),
        ("teenxy|outdoor", "TEENXY·Outdoor"),
        ("teenxy|petite", "TEENXY·Petite"),
        ("teenxy|pov", "TEENXY·Pov"),
        ("teenxy|public", "TEENXY·Public"),
        ("teenxy|redhead", "TEENXY·Redhead"),
        ("teenxy|shower", "TEENXY·Shower"),
        ("teenxy|stockings", "TEENXY·Stockings"),
        ("teenxy|threesome", "TEENXY·Threesome"),
        ("teenxy|uniform", "TEENXY·Uniform"),
        ("teenxy|voyeur", "TEENXY·Voyeur"),
        ("teenxy|wife", "TEENXY·Wife"),
        ("teenxy|pussy-licking", "TEENXY·Pussy Licking"),
        ("teenxy|indian-porn", "TEENXY·Indian Porn"),
        ("teenxy|hard", "TEENXY·Hard"),
        ("teenxy|female-masturbation", "TEENXY·Female Masturbation"),
        ("teenxy|solo-girls", "TEENXY·Solo Girls"),
        ("teenxy|bald-pussies", "TEENXY·Bald Pussies"),
        ("teenxy|handjobs", "TEENXY·Handjobs"),
        ("xnxx|all", "XNXX·全部最新"),
        ("ph|new", "Pornhub·最新"),
        ("youporn|new", "YouPorn·全部最新"),
        ("youporn|asian", "YouPorn·亚洲"),
        ("redtube|new", "RedTube·全部最新"),
        ("redtube|asian", "RedTube·亚洲"),
        ("tube8|new", "Tube8·全部最新"),
        ("tube8|asian", "Tube8·亚洲"),
        ("eporner|new", "Eporner·全部最新"),
        ("eporner|asian", "Eporner·亚洲"),
        ("pornone|new", "PornOne·全部最新"),
        ("pornone|asian", "PornOne·亚洲"),
        ("xhamster|new", "xHamster·全部最新"),
        ("xhamster|asian", "xHamster·亚洲"),
        ("txxx|new", "TXXX·全部最新"),
        ("txxx|asian", "TXXX·亚洲"),
        ("thumbzilla|new", "Thumbzilla·全部最新"),
        ("sunporno|new", "SunPorno·全部最新"),
        ("sunporno|asian", "SunPorno·亚洲"),
        ("empflix|new", "EmpFlix·全部最新"),
        ("pornzog|new", "PornZog·全部最新"),
        ("pornzog|asian", "PornZog·亚洲"),
        ("rule34|new", "Rule34Video·全部最新"),
        ("rule34|asian", "Rule34Video·亚洲"),
        ("hanime|new", "Hanime·全部最新"),
        ("netflav|new", "Netflav·全部最新"),
        ("netflav|asian", "Netflav·亚洲"),
        ("hclips|new", "HClips·全部最新"),
        ("hclips|asian", "HClips·亚洲"),
        ("upornia|new", "Upornia·全部最新"),
        ("upornia|asian", "Upornia·亚洲"),
        ("hdzog|new", "HDZog·全部最新"),
        ("hdzog|asian", "HDZog·亚洲"),
        ("youporn|japanese", "YouPorn·日本"),
        ("youporn|korean", "YouPorn·韩国"),
        ("youporn|russian", "YouPorn·俄罗斯"),
        ("youporn|lesbian", "YouPorn·女同"),
        ("redtube|japanese", "RedTube·日本"),
        ("redtube|korean", "RedTube·韩国"),
        ("redtube|russian", "RedTube·俄罗斯"),
        ("redtube|lesbian", "RedTube·女同"),
        ("tube8|japanese", "Tube8·日本"),
        ("tube8|korean", "Tube8·韩国"),
        ("tube8|russian", "Tube8·俄罗斯"),
        ("tube8|lesbian", "Tube8·女同"),
        ("eporner|japanese", "Eporner·日本"),
        ("eporner|korean", "Eporner·韩国"),
        ("eporner|russian", "Eporner·俄罗斯"),
        ("eporner|lesbian", "Eporner·女同"),
        ("pornone|japanese", "PornOne·日本"),
        ("pornone|korean", "PornOne·韩国"),
        ("pornone|russian", "PornOne·俄罗斯"),
        ("pornone|lesbian", "PornOne·女同"),
        ("xhamster|japanese", "xHamster·日本"),
        ("xhamster|korean", "xHamster·韩国"),
        ("xhamster|russian", "xHamster·俄罗斯"),
        ("xhamster|lesbian", "xHamster·女同"),
        ("txxx|japanese", "TXXX·日本"),
        ("txxx|korean", "TXXX·韩国"),
        ("txxx|russian", "TXXX·俄罗斯"),
        ("txxx|lesbian", "TXXX·女同"),
        ("pornzog|japanese", "PornZog·日本"),
        ("pornzog|korean", "PornZog·韩国"),
        ("pornzog|russian", "PornZog·俄罗斯"),
        ("pornzog|lesbian", "PornZog·女同"),
        ("rule34|japanese", "Rule34Video·日本"),
        ("rule34|korean", "Rule34Video·韩国"),
        ("rule34|russian", "Rule34Video·俄罗斯"),
        ("rule34|lesbian", "Rule34Video·女同"),
        ("netflav|japanese", "Netflav·日本"),
        ("netflav|korean", "Netflav·韩国"),
        ("netflav|russian", "Netflav·俄罗斯"),
        ("netflav|lesbian", "Netflav·女同"),
        ("hclips|japanese", "HClips·日本"),
        ("hclips|korean", "HClips·韩国"),
        ("hclips|russian", "HClips·俄罗斯"),
        ("hclips|lesbian", "HClips·女同"),
        ("upornia|japanese", "Upornia·日本"),
        ("upornia|korean", "Upornia·韩国"),
        ("upornia|russian", "Upornia·俄罗斯"),
        ("upornia|lesbian", "Upornia·女同"),
        ("hdzog|japanese", "HDZog·日本"),
        ("hdzog|korean", "HDZog·韩国"),
        ("hdzog|russian", "HDZog·俄罗斯"),
        ("hdzog|lesbian", "HDZog·女同"),
        ("thumbzilla|asian", "Thumbzilla·亚洲"),
        ("thumbzilla|japanese", "Thumbzilla·日本"),
        ("thumbzilla|korean", "Thumbzilla·韩国"),
        ("thumbzilla|russian", "Thumbzilla·俄罗斯"),
        ("thumbzilla|lesbian", "Thumbzilla·女同"),
        ("sunporno|japanese", "SunPorno·日本"),
        ("sunporno|korean", "SunPorno·韩国"),
        ("sunporno|russian", "SunPorno·俄罗斯"),
        ("empflix|asian", "EmpFlix·亚洲"),
        ("empflix|japanese", "EmpFlix·日本"),
        ("empflix|korean", "EmpFlix·韩国"),
        ("empflix|russian", "EmpFlix·俄罗斯"),
        ("empflix|lesbian", "EmpFlix·女同"),
        ("elitebabes|korean", "EliteBabes·韩国"),
        ("elitebabes|lesbian", "EliteBabes·女同"),
    ]
    BLOCK_WORDS = ("teen", "school", "college", "18 year", "18-year", "young girl", "little girl")
    _sess = None
    _cache = {}
    _hanime_cache = (0, [])

    def _session(self):
        if Spider._sess is None:
            import requests
            sess = requests.Session()
            try:
                from requests.adapters import HTTPAdapter
                ad = HTTPAdapter(pool_connections=32, pool_maxsize=32, max_retries=0)
                sess.mount("https://", ad)
                sess.mount("http://", ad)
            except Exception:
                pass
            Spider._sess = sess
        return Spider._sess

    def _cached(self, key, ttl, fn):
        import time
        now = time.time()
        hit = Spider._cache.get(key)
        if hit and now - hit[0] < ttl:
            return hit[1]
        val = fn()
        if val:
            Spider._cache[key] = (now, val)
        return val

    def getName(self):
        return "鲍鱼影视1080p极速版"

    def init(self, extend=""):
        pass

    def getDependence(self):
        return []

    def isVideoFormat(self, url):
        return bool(re.search(r"\.(mp4|m3u8)(\?|$)", url or "", re.I))

    def manualVideoCheck(self):
        return False

    def destroy(self):
        pass

    def localProxy(self, param):
        return None

    def _fetch_text(self, url, referer=None):
        return self._fetch_url(url, referer or (self.HOST + "/"))

    def _clean(self, s):
        return html_lib.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()

    def _parse_list(self, page_html):
        items, seen = [], set()
        blocks = re.findall(r'<p class="item[^"]*">(.*?)</p>', page_html or "", re.S) or [page_html or ""]
        for block in blocks:
            m = re.search(r'href="(?:https://teenxy\.com)?(/videos/\d+/[^"]+/)"', block)
            if not m or m.group(1) in seen:
                continue
            path = m.group(1)
            title_m = re.search(r'class="title">\s*(.*?)\s*</span>', block, re.S)
            alt_m = re.search(r'alt="([^"]+)"', block)
            title = self._clean(title_m.group(1) if title_m else (alt_m.group(1) if alt_m else ""))
            if not title:
                title = path.strip("/").split("/")[-1].replace("-", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="([^"]+)"', block)
            pic = pic_m.group(1) if pic_m else ""
            pm = re.match(r"^/(\d+)/(\d+)/1$", pic)
            if pm:
                # 站内简写 /12000/12302/1 不是真图片，要换成 CDN 封面
                pic = "https://icdn04.teenxy.com/%s/%s/preview_360p.mp4.jpg" % (pm.group(1), pm.group(2))
            elif pic.startswith("/"):
                pic = self.HOST + pic
            dur_m = re.search(r'class="duration">\s*([^<]+)</span>', block)
            seen.add(path)
            items.append({
                "vod_id": self.HOST + path,
                "vod_name": title,
                "vod_pic": pic,
                "vod_remarks": self._clean(dur_m.group(1)) if dur_m else "",
            })
        return items

    def homeContent(self, filter):
        return {
            "class": [{"type_id": tid, "type_name": name} for tid, name in self.CATS],
            "filters": {},
            "list": self._home_list(),
        }

    def homeVideoContent(self):
        return {"list": self._home_list()}

    def _home_list(self):
        def build():
            jobs = [
                lambda: self._parse_list(self._fetch_text(self.HOST + "/new/")),
                lambda: self._parse_list(self._fetch_text(self.HOST + "/asian-porn/")),
                lambda: self._parse_xv(self._fetch_url(
                    "https://www.xvideos.com/?k=asian+model&p=0", "https://www.xvideos.com/"),
                    "https://www.xvideos.com", "XVideos"),
            ]
            out, seen = [], set()
            try:
                from concurrent.futures import ThreadPoolExecutor, as_completed
                ex = ThreadPoolExecutor(max_workers=3)
                futs = [ex.submit(j) for j in jobs]
                parts = []
                try:
                    for f in as_completed(futs, timeout=5):
                        parts.append(f.result() or [])
                except Exception:
                    pass
                ex.shutdown(wait=False, cancel_futures=True)
            except Exception:
                parts = []
            for part in parts:
                for v in part:
                    if v.get("vod_id") not in seen:
                        seen.add(v.get("vod_id")); out.append(v)
            return out[:60]
        return self._cached("home", 180, build)

    def categoryContent(self, tid, pg, filter, extend):
        key = "cat|%s|%s" % (tid, pg)
        hit = self._cached(key, 180, lambda: None)
        if hit:
            return hit
        r = self._category_once(tid, pg, filter, extend)
        if not r.get("list"):
            r = self._category_once(tid, pg, filter, extend)
        if r.get("list"):
            import time
            Spider._cache[key] = (time.time(), r)
        return r

    def _category_once(self, tid, pg, filter, extend):
        tid = tid or "teenxy|search/Nikia"
        try:
            page = int(pg)
        except Exception:
            page = 1
        page = max(1, page)
        site, _, path = tid.partition("|")
        vids, pagecount = [], 1
        try:
            if site == "xv":
                if path == "home":
                    url = "https://www.xvideos.com/" if page <= 1 else "https://www.xvideos.com/new/%d" % (page - 1)
                else:
                    url = "https://www.xvideos.com/?k=%s&p=%d" % (quote(path), page - 1)
                vids = self._parse_xv(self._fetch_url(url, "https://www.xvideos.com/"), "https://www.xvideos.com", "XVideos")
                pagecount = 999
            elif site == "xnxx":
                if path == "all":
                    # XNXX 首页/最新页是 JS 空壳抓不到，用宽搜索翻页代替全部
                    url = "https://www.xnxx.com/search/a/%d" % (page - 1)
                elif path == "home":
                    url = "https://www.xnxx.com/best/2026-12" if page <= 1 else "https://www.xnxx.com/search/asian/%d" % (page - 1)
                else:
                    url = "https://www.xnxx.com/search/%s/%d" % (quote(path), page - 1)
                vids = self._parse_xv(self._fetch_url(url, "https://www.xnxx.com/"), "https://www.xnxx.com", "XNXX")
                pagecount = 999
            elif site == "porntrex":
                base = "https://www.porntrex.com/" + path.strip("/") + "/"
                url = base if page <= 1 else base + "%d/" % page
                vids = self._parse_porntrex(self._fetch_url(url, "https://www.porntrex.com/"))
                pagecount = 999
            elif site == "ph":
                if path == "new":
                    url = "https://www.pornhub.com/video?o=cm&page=%d" % page
                elif path == "asian":
                    url = "https://www.pornhub.com/video?c=1&page=%d" % page
                elif path.startswith("search/"):
                    url = "https://www.pornhub.com/video/search?search=%s&page=%d" % (quote(path[7:]), page)
                elif path == "nikia":
                    url = "https://www.pornhub.com/video/search?search=Nikia&page=%d" % page
                else:
                    url = "https://www.pornhub.com/video?o=mv&page=%d" % page
                vids = self._parse_ph(self._fetch_ph(url))
                pagecount = 999
            elif site in ("txxx", "hclips", "upornia", "hdzog"):
                _hosts = {"txxx": ("txxx.com", "TXXX"), "hclips": ("hclips.com", "HClips"),
                          "upornia": ("upornia.com", "Upornia"), "hdzog": ("hdzog.com", "HDZog")}
                _h, _l = _hosts[site]
                if path == "new":
                    vids = self._txxx_list(page, host=_h, label=_l)
                elif path == "asian":
                    vids = self._txxx_list(page, asian=True, host=_h, label=_l)
                else:
                    vids = self._txxx_list(page, key=path, host=_h, label=_l)
                pagecount = 999
            elif site in self.TUBE:
                if path == "new" and site == "netflav" and page > 1:
                    vids = self._tube_list(site, page, key="")
                elif path == "new":
                    vids = self._tube_list(site, page)
                else:
                    vids = self._tube_list(site, page, key=path)
                pagecount = 999
            else:
                path = (path or "search/Nikia").strip("/")
                if page <= 1:
                    url = "%s/%s/" % (self.HOST, path)
                    pagecount = 999
                elif path.startswith("search/") or path in ("new", "best"):
                    url = "%s/%s/%d/" % (self.HOST, path, page)
                    pagecount = 999
                else:
                    url = "%s/%s/best/%d/" % (self.HOST, path, page)
                    pagecount = 999
                vids = self._parse_list(self._fetch_text(url))
                for v in vids:
                    v["vod_remarks"] = ("TEENXY " + v.get("vod_remarks", "")).strip()
        except Exception:
            vids = []
        seen=set(); uniq=[]
        for v in vids:
            if v.get("vod_id") not in seen:
                seen.add(v.get("vod_id")); uniq.append(v)
        vids=uniq
        if vids and len(vids) < 15 and site not in ("pornone", "xv", "xnxx"):
            pagecount = page
        if site == "pornzog" or (site == "sunporno" and path != "new") or (site == "elitebabes" and path != "new"):
            pagecount = page
        return {"list": vids, "page": page, "pagecount": pagecount if vids else 1,
                "limit": 60, "total": 999999 if vids else 0}

    def detailContent(self, ids):
        page = ids[0] if ids else self.HOST + "/search/Nikia/"
        title = page.rstrip("/").split("/")[-1].replace("-", " ").strip() or "视频"
        page_html = self._fetch_text(page)
        t = re.search(r'property="og:title" content="([^"]+)"', page_html or "")
        if t and not any(w in t.group(1).lower() for w in self.BLOCK_WORDS):
            title = self._clean(t.group(1))
        pic_m = re.search(r'property="og:image" content="([^"]+)"', page_html or "")
        return {"list": [{
            "vod_id": page,
            "vod_name": title,
            "vod_pic": pic_m.group(1) if pic_m else "",
            "vod_remarks": "",
            "vod_actor": "Nikia" if "nikia" in page.lower() else "",
            "vod_content": title,
            "vod_play_from": "1080P$$$720P",
            "vod_play_url": "1080P$" + page + "|1080$$$720P$" + page + "|720",
        }]}

    def searchContent(self, key, quick, pg="1"):
        key = (key or "").strip()
        if not key:
            return {"list": [], "page": 1, "pagecount": 1, "limit": 60, "total": 0}
        try:
            spage = max(1, int(pg))
        except Exception:
            spage = 1
        def job_teenxy():
            url = "%s/search/%s/" % (self.HOST, quote(key))
            if spage > 1:
                url += "%d/" % spage
            t = self._parse_list(self._fetch_text(url))
            for v in t:
                v["vod_remarks"] = ("TEENXY " + v.get("vod_remarks", "")).strip()
            return t
        jobs = [
            job_teenxy,
            lambda: self._parse_xv(self._fetch_url("https://www.xvideos.com/?k=%s&p=%d" % (quote(key), spage - 1), "https://www.xvideos.com/"),
                                   "https://www.xvideos.com", "XVideos"),
            lambda: self._parse_xv(self._fetch_url("https://www.xnxx.com/search/%s/%d" % (quote(key), spage - 1), "https://www.xnxx.com/"),
                                   "https://www.xnxx.com", "XNXX"),
            lambda: self._parse_porntrex(self._fetch_url("https://www.porntrex.com/search/%s/%s" % (quote(key), ("%d/" % spage) if spage > 1 else ""), "https://www.porntrex.com/")),
            lambda: self._parse_ph(self._fetch_ph("https://www.pornhub.com/video/search?search=%s&page=%d" % (quote(key), spage))),
        ] + [(lambda s=site: self._tube_list(s, spage, key=key)) for site in self.TUBE] + [lambda: self._txxx_list(spage, key=key)] + [(lambda h=h, l=l: self._txxx_list(spage, key=key, host=h, label=l)) for h, l in (("hclips.com", "HClips"), ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))]
        results = [[] for _ in jobs]
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=24)
            fut_map = {ex.submit(j): i for i, j in enumerate(jobs)}
            try:
                for f in as_completed(fut_map, timeout=7):
                    try:
                        results[fut_map[f]] = (f.result() or [])[:40]
                    except Exception:
                        results[fut_map[f]] = []
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            for i, j in enumerate(jobs):
                try:
                    results[i] = j() or []
                except Exception:
                    results[i] = []
        vids, seen = [], set()
        for part in results:
            for v in part:
                if v.get("vod_id") in seen:
                    continue
                seen.add(v.get("vod_id"))
                vids.append(v)
        return {"list": vids, "page": spage, "pagecount": 999 if vids else spage, "limit": 200, "total": len(vids)}

    def _direct_url(self, page_url):
        if self.isVideoFormat(page_url):
            return page_url
        page_html = self._fetch_text(page_url).replace("\\/", "/").replace("&amp;", "&")
        found = []
        for pat in [
            r'''(?:file|src|url|video_url|source)\s*[:=]\s*["']([^"']+\.(?:mp4|m3u8)[^"']*)["']''',
            r'''["'](https?://[^"']+\.(?:mp4|m3u8)[^"']*)["']''',
        ]:
            for m in re.findall(pat, page_html, re.I):
                m = m.split(" ")[0].split(",")[0].replace("&amp;", "&").replace("&#038;", "&")
                low = m.lower()
                if (m not in found and "preview" not in low and "trailer" not in low
                        and ".mp4/" not in low and not low.split("?")[0].endswith((".jpg", ".png", ".webp"))
                        and "thumb" not in low and ".t.h265" not in low and "/plain/rs:fit:192" not in low):
                    found.append(m)
        if not found:
            return ""
        found.sort(key=lambda u: (0 if ".m3u8" in u.lower() else 1, -len(u)))
        return found[0]

    def _resolve_m3u8(self, page, quality="1080"):
        # TEENXY 的 get_file 地址会跳转到 CDN，返回 HLS 主列表；
        # 必须用同一个会话先开页面再取列表，解析出真正的 .m3u8，壳子才能播。
        from urllib.parse import urljoin
        headers = dict(self.HEADERS)
        headers["Accept"] = "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
        headers["Accept-Language"] = "zh-CN,zh;q=0.9,en;q=0.8"
        master_url, master_text = "", ""
        try:
            import requests
            for _ in range(2):
                sess = self._session()
                r = sess.get(page, headers=headers, timeout=2.5)
                page_html = (r.text or "").replace("\\/", "/").replace("&amp;", "&")
                from urllib.parse import urljoin as _join
                cands = [_join(self.HOST + "/", u) for u in re.findall(r'["\']([^"\']*get_file[^"\']*)["\']', page_html)
                         if "preview" not in u.lower()]
                if not cands:
                    return ""
                h2 = dict(headers)
                h2["Referer"] = page
                mr = sess.get(cands[0], headers=h2, timeout=2.5)
                master_url, master_text = mr.url, mr.text or ""
                if "#EXTM3U" in master_text:
                    break
        except Exception:
            return ""
        if "#EXTM3U" not in master_text:
            return ""
        if "#EXTINF" in master_text:
            return master_url
        variants = [l.strip() for l in master_text.splitlines() if l.strip() and not l.startswith("#")]
        if not variants:
            return master_url
        pick = variants[-1]
        for v in variants:
            if quality in v:
                pick = v
        return urljoin(master_url, pick)

    def playerContent(self, flag, id, vipFlags):
        page = id or self.HOST
        quality = "1080"
        if "|" in page:
            page, quality = page.rsplit("|", 1)
        headers = dict(self.HEADERS)
        headers["Referer"] = page if page.startswith("http") else self.HOST + "/"
        # 其他站先走各自的直链
        try:
            if "xvideos.com" in page or "xnxx.com" in page:
                html = self._fetch_url(page, page).replace("\\/", "/")
                m = re.findall(r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*', html)
                if m:
                    return {"parse": 0, "jx": 0, "playUrl": "", "url": m[0], "header": headers}
            if "pornhub.com" in page:
                html = self._fetch_ph(page).replace("\\/", "/").replace("&amp;", "&")
                urls = sorted(set(re.findall(r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*', html)))
                pick = [u for u in urls if quality + "P" in u] or [u for u in urls if "720P" in u] or urls[:1]
                if pick:
                    return {"parse": 0, "jx": 0, "playUrl": "", "url": pick[0], "header": headers}
            if any(h in page for h in ("txxx.com", "hclips.com", "upornia.com", "hdzog.com")):
                u = self._txxx_direct(page)
                if u:
                    return {"parse": 0, "jx": 0, "playUrl": "", "url": u, "header": headers}
            if "porntrex.com" in page:
                u = self._porntrex_direct(page, quality)
                if u:
                    return {"parse": 0, "jx": 0, "playUrl": "", "url": u, "header": headers}
            if any(h in page for h in ("redtube.com", "youporn.com", "tube8.com")):
                html = self._fetch_url(page, page).replace("\\/", "/")
                m = re.search(r'mediaDefinitions"\s*:\s*(\[.*?\])\s*[,}]', html, re.S)
                if m:
                    import json as _json
                    try:
                        defs = _json.loads(m.group(1))
                    except Exception:
                        defs = []
                    pick = None
                    for d in defs:
                        if d.get("format") == "hls" and d.get("videoUrl"):
                            pick = d["videoUrl"]
                    if not pick:
                        for d in defs:
                            if d.get("videoUrl"):
                                pick = d["videoUrl"]
                    if pick:
                        if pick.startswith("/"):
                            from urllib.parse import urljoin
                            pick = urljoin(page, pick)
                        return {"parse": 0, "jx": 0, "playUrl": "", "url": pick, "header": headers}
            if "hanime.tv" in page:
                slug = page.rstrip("/").split("/")[-1]
                for api in ("https://guest.freeanimehentai.net/api/v11/videos/%s/streams" % slug,
                            "https://guest.freeanimehentai.net/api/v11/video/%s" % slug):
                    raw = self._fetch_url(api, "https://hanime.tv/") or ""
                    mm = re.findall(r'https?://[^\s"\'<>]+\.(?:m3u8|mp4)[^\s"\'<>]*', raw.replace("\\/", "/"))
                    mm = [u for u in mm if "thumb" not in u.lower() and "preview" not in u.lower()]
                    if mm:
                        return {"parse": 0, "jx": 0, "playUrl": "", "url": mm[0], "header": headers}
            if "pornzog.com" in page:
                html = self._fetch_url(page, page)
                m = re.search(r"videotxxx\.com/embed/(\d+)", html or "")
                if m:
                    u = self._txxx_direct("https://videotxxx.com/videos/%s/" % m.group(1))
                    if u:
                        return {"parse": 0, "jx": 0, "playUrl": "", "url": u, "header": headers}
        except Exception:
            pass
        m3u8 = ""
        if "teenxy.com" in page:
            try:
                m3u8 = self._resolve_m3u8(page, quality)
            except Exception:
                m3u8 = ""
        if m3u8 and m3u8.startswith("http"):
            return {"parse": 0, "jx": 0, "playUrl": "", "url": m3u8, "header": headers}
        direct = self._direct_url(page)
        if direct and direct.startswith("http"):
            return {"parse": 0, "jx": 0, "playUrl": "", "url": direct, "header": headers}
        return {"parse": 1, "jx": 0, "playUrl": "", "url": page, "header": headers}

    def _fetch_url(self, url, referer):
        headers = dict(self.HEADERS)
        headers["Referer"] = referer
        headers["Accept-Language"] = "en-US,en;q=0.9,zh-CN;q=0.8"
        try:
            r = self._session().get(url, headers=headers, timeout=2.5)
            return r.text or ""
        except Exception as e:
            if type(e).__name__ in ("Timeout", "ReadTimeout", "ConnectTimeout"):
                return ""
        try:
            rsp = self.fetch(url, headers=headers)
            return getattr(rsp, "text", "") or ""
        except Exception:
            return ""


    # 真站：直接去各站官网抓列表（不是在 XVideos 里搜关键词）
    TUBE = {
        "youporn": ("YouPorn", "https://www.youporn.com",
                    "https://www.youporn.com/?page={page}",
                    "https://www.youporn.com/search/?query={key}&page={page}",
                    r'href="(/watch/\d+/[^"]*)"'),
        "redtube": ("RedTube", "https://www.redtube.com",
                    "https://www.redtube.com/newest?page={page}",
                    "https://www.redtube.com/?search={key}&page={page}",
                    r'href="(/\d+)"'),
        "tube8": ("Tube8", "https://www.tube8.com",
                  "https://www.tube8.com/newest/page/{page}/",
                  "https://www.tube8.com/searches.html?q={key}&page={page}",
                  r'href="(/porn-video/\d+/)"'),
        "eporner": ("Eporner", "https://www.eporner.com",
                    "https://www.eporner.com/{page}/",
                    "https://www.eporner.com/search/{key}/{page}/",
                    r'href="(/video-[A-Za-z0-9]+/[^"]+/)"'),
        "pornone": ("PornOne", "https://pornone.com",
                    "https://pornone.com/{page}/",
                    "https://pornone.com/search/?q={key}&page={page}",
                    r'href="(https://pornone\.com/[^/"]+/[^/"]+/\d+/)"'),
        "xhamster": ("xHamster", "https://xhamster.com",
                     "https://xhamster.com/newest/{page}",
                     "https://xhamster.com/search/{key}?page={page}",
                     r'(https://xhamster\.com/videos/[a-z0-9-]+)'),
        "thumbzilla": ("Thumbzilla", "https://www.thumbzilla.com",
                       "https://www.thumbzilla.com/?page={page}",
                       "https://www.thumbzilla.com/search/?query={key}&page={page}",
                       r'href="(/watch/\d+/)"'),
        "sunporno": ("SunPorno", "https://www.sunporno.com",
                     "https://www.sunporno.com/trending/{page}/",
                     "https://www.sunporno.com/search/{key}/",
                     r'href="(https://www\.sunporno\.com/v/\d+/[^"]+/)"'),
        "empflix": ("EmpFlix", "https://www.empflix.com",
                    "https://www.empflix.com/featured/{page}",
                    "https://www.empflix.com/search?what={key}&page={page}",
                    r'href="(https://www\.empflix\.com/[^"]+/video\d+)"'),
        "pornzog": ("PornZog", "https://pornzog.com",
                    "https://pornzog.com/latest-updates/{page}/",
                    "https://pornzog.com/search/?q={key}",
                    r'href="(/video/\d+/[^"]+/)"'),
        "rule34": ("Rule34Video", "https://rule34video.com",
                   "https://rule34video.com/latest-updates/{page}/",
                   "https://rule34video.com/search/{key}/{page}/",
                   r'href="(https://rule34video\.com/video/\d+/[^"]+/)"'),
        "hanime": ("Hanime", "https://hanime.tv",
                   "https://hanime.tv/?page={page}",
                   "https://hanime.tv/search?query={key}&page={page}",
                   r'href="(/videos/hentai/[^"]+)"'),
        "elitebabes": ("EliteBabes", "https://www.elitebabes.com",
                       "https://www.elitebabes.com/sort/videos/",
                       "https://www.elitebabes.com/?s={key}",
                       r'href="(https://www\.elitebabes\.com/[a-z0-9-]+/)"'),
        "netflav": ("Netflav", "https://netflav.com",
                    "https://netflav.com/?page={page}",
                    "https://netflav.com/search?keyword={key}&page={page}",
                    r'href="(/video\?id=[A-Za-z0-9]+)"'),
    }

    def _parse_tube(self, page_html, site):
        if site == "xhamster":
            text0 = (page_html or "").replace("\\/", "/")
            items0, seen0 = [], set()
            for m0 in re.finditer(
                    r'"title"\s*:\s*"([^"]+)"[^}]{0,400}?"pageURL"\s*:\s*"([^"]+)"[^}]{0,300}?"thumbURL"\s*:\s*"([^"]+)"',
                    text0):
                url0 = m0.group(2)
                if url0 in seen0:
                    continue
                title0 = self._clean(m0.group(1))
                if not title0 or any(w in title0.lower() for w in self.BLOCK_WORDS):
                    continue
                seen0.add(url0)
                items0.append({"vod_id": url0, "vod_name": title0,
                               "vod_pic": m0.group(3), "vod_remarks": "xHamster"})
                if len(items0) >= 60:
                    break
            if items0:
                return items0
        name, host, _l, _s, pat = self.TUBE[site]
        items, seen = [], set()
        text = (page_html or "").replace("\\/", "/")
        for m in re.finditer(pat, text):
            path = m.group(1)
            url = path if path.startswith("http") else host + path
            if url in seen:
                continue
            seg = text[max(0, m.start() - 600):m.start() + 900]
            junk = {"quality", "duration", "rating", "views", "uploader", "add to", "hd video", "xh"}
            cands = []
            for attr in ("aria-label", "title", "alt"):
                for v in re.findall(attr + r'="([^"]{4,160})"', seg):
                    v = self._clean(v)
                    if v and v.lower() not in junk and not v.isdigit():
                        cands.append(v)
            title = max(cands, key=len) if cands else ""
            if len(title) < 8:
                parts = [x for x in url.rstrip("/").split("/") if x and not x.isdigit()]
                slug = parts[-1] if parts else ""
                if slug and not re.fullmatch(r"video-[A-Za-z0-9]+", slug):
                    title = slug.replace("-", " ").strip().title() or title
            if not title:
                title = name + "视频"
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pm = re.search(r'(?:data-poster|data-srcset|data-path|data-original|data-lazy-src|data-src|src)=["\'](https?://[^"\' ]+)', text[m.start():m.start() + 2200])
            if not pm:
                pm = re.search(r'(?:data-poster|data-original|data-lazy-src|data-src|src)=["\'](https?://[^"\' ]+)',
                               text[max(0, m.start() - 1200):m.start()])
            seen.add(url)
            items.append({"vod_id": url, "vod_name": title,
                          "vod_pic": pm.group(1).replace("&amp;", "&") if pm else "",
                          "vod_remarks": name})
            if len(items) >= 60:
                break
        if site == "elitebabes":
            nav = {"sort", "explore", "search", "faves", "random", "tag", "collections",
                   "community", "contact", "contribute", "advertisers", "model", "models"}
            items = [v for v in items
                     if v["vod_id"].rstrip("/").split("/")[-1] not in nav]
        if site == "xhamster" and any(not v.get("vod_pic") for v in items):
            pic_map = {}
            for pm2 in re.finditer(r'"pageURL"\s*:\s*"([^"]+)"[^}]*?"thumbURL"\s*:\s*"([^"]+)"', text):
                slug2 = pm2.group(1).replace("\\/", "/").rstrip("/").split("/")[-1]
                pic_map[slug2] = pm2.group(2).replace("\\/", "/")
            for v in items:
                if not v.get("vod_pic"):
                    slug3 = v["vod_id"].rstrip("/").split("/")[-1]
                    v["vod_pic"] = pic_map.get(slug3, "") or next(
                        (p for k2, p in pic_map.items() if k2.startswith(slug3)), "")
        if site == "netflav" and any(not v.get("vod_pic") for v in items):
            pic_map = {}
            mm = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page_html or "", re.S)
            if mm:
                try:
                    import json as _json
                    stack = [_json.loads(mm.group(1))]
                    while stack:
                        o = stack.pop()
                        if isinstance(o, dict):
                            vid2 = o.get("videoId") or o.get("_id")
                            pic2 = o.get("preview") or o.get("preview_hp")
                            if vid2 and isinstance(pic2, str) and pic2.startswith("http"):
                                pic_map[str(vid2)] = pic2
                            stack.extend(o.values())
                        elif isinstance(o, list):
                            stack.extend(o)
                except Exception:
                    pass
            for v in items:
                if not v.get("vod_pic"):
                    km = re.search(r'[?&]id=([A-Za-z0-9]+)', v["vod_id"])
                    if km:
                        v["vod_pic"] = pic_map.get(km.group(1), "")
        return items

    def _hanime_list(self, page, key=None):
        import json as _json, time
        now = time.time()
        ts, data = Spider._hanime_cache
        if not data or now - ts > 600:
            raw = self._fetch_url("https://guest.freeanimehentai.net/api/v11/search_hvs",
                                  "https://hanime.tv/")
            try:
                data = _json.loads(raw).get("data") or []
            except Exception:
                data = []
            if data:
                Spider._hanime_cache = (now, data)
        items = list(data)
        if key:
            k = key.lower()
            items = [v for v in items
                     if k in (v.get("name") or "").lower()
                     or any(k in str(t).lower() for t in (v.get("tags") or []))]
        else:
            items.sort(key=lambda v: v.get("created_at_unix") or 0, reverse=True)
        start = (max(1, page) - 1) * 60
        out = []
        for v in items[start:start + 60]:
            title = self._clean(v.get("name") or "")
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            out.append({"vod_id": "https://hanime.tv/videos/hentai/" + (v.get("slug") or ""),
                        "vod_name": title,
                        "vod_pic": v.get("cover_url") or v.get("poster_url") or "",
                        "vod_remarks": "Hanime"})
        return out

    def _tube_list(self, site, page, key=None):
        if site == "hanime":
            return self._hanime_list(page, key=key)
        name, host, list_t, search_t, _p = self.TUBE[site]
        if site == "elitebabes":
            if key:
                url = "https://www.elitebabes.com/?s=%s&paged=%d" % (quote(key), page)
            elif page <= 1:
                url = "https://www.elitebabes.com/sort/videos/"
            else:
                url = "https://www.elitebabes.com/sort/videos/page/%d/" % page
            return self._parse_tube(self._fetch_url(url, host + "/"), site)
        if key is not None:
            url = search_t.format(key=quote(key), page=page)
        else:
            url = list_t.format(page=page)
        return self._parse_tube(self._fetch_url(url, host + "/"), site)


    def _txxx_list(self, page, key=None, asian=False, host="txxx.com", label="TXXX"):
        import json as _json
        if key:
            url = ("https://%s/api/videos2.php?params=86400/str/relevance/60/search..%d.all..&s=%s" % (host, page, quote(key)))
        elif asian:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/categories.asian.%d.all...jsond" % (host, page))
        else:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/..%d.all...jsond" % (host, page))
        try:
            data = _json.loads(self._fetch_url(url, "https://%s/" % host))
        except Exception:
            return []
        items = []
        for v in data.get("videos") or []:
            title = self._clean(v.get("title") or "")
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            items.append({
                "vod_id": "https://%s/videos/%s/%s/" % (host, v.get("video_id"), v.get("dir") or ""),
                "vod_name": title,
                "vod_pic": v.get("scr") or "",
                "vod_remarks": (label + " " + (v.get("duration") or "")).strip(),
            })
        return items

    def _txxx_direct(self, page):
        import json as _json, base64 as _b64
        m = re.search(r"/videos/(\d+)/", page)
        if not m:
            return ""
        try:
            _host = re.search(r"https?://([^/]+)/", page).group(1)
            data = _json.loads(self._fetch_url(
                "https://%s/api/videofile.php?video_id=%s&lifetime=8640000" % (_host, m.group(1)),
                "https://%s/" % _host))
        except Exception:
            return ""
        look = {"\u0405": "S", "\u0406": "I", "\u0408": "J", "\u0410": "A", "\u0412": "B",
                "\u0415": "E", "\u041a": "K", "\u041c": "M", "\u041d": "H", "\u041e": "O",
                "\u0420": "P", "\u0421": "C", "\u0422": "T", "\u0425": "X",
                "\u0430": "a", "\u0435": "e", "\u043e": "o", "\u0440": "p", "\u0441": "c",
                "\u0443": "y", "\u0445": "x", "~": "=", ",": "+"}
        for f in data or []:
            enc = f.get("video_url") or ""
            if not enc:
                continue
            try:
                dec = _b64.b64decode("".join(look.get(ch, ch) for ch in enc)).decode("utf-8", "ignore")
            except Exception:
                continue
            dec = dec.replace(".mp4/>", ".mp4/?")
            if dec.startswith("/get_file/"):
                return "https://" + _host + dec
        return ""

    def _parse_xv(self, page_html, host, site_name):
        items, seen = [], set()
        for block in (page_html or "").split("thumb-block")[1:]:
            m = re.search(r'href="(/video[.-][^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            path = m.group(1)
            title_m = re.search(r'class="title">\s*<a[^>]*title="([^"]+)"', block, re.S)
            if not title_m:
                title_m = re.search(r'title="([^"]+)"', block)
            title = self._clean(title_m.group(1)) if title_m else path.split("/")[-1].replace("_", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="(https?://[^"]+)"', block)
            dur_m = re.search(r'class="duration">\s*([^<]+)</span>', block)
            seen.add(path)
            items.append({
                "vod_id": host + path,
                "vod_name": title,
                "vod_pic": pic_m.group(1) if pic_m else "",
                "vod_remarks": (site_name + " " + (self._clean(dur_m.group(1)) if dur_m else "")).strip(),
            })
            if len(items) >= 60:
                break
        return items

    def _parse_porntrex(self, page_html):
        items, seen = [], set()
        for block in (page_html or "").split("video-item")[1:]:
            m = re.search(r'href="(https://www\.porntrex\.com/video/\d+/[^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            url = m.group(1)
            alt_m = re.search(r'alt="([^"]+)"', block)
            title = self._clean(alt_m.group(1)) if alt_m else url.rstrip("/").split("/")[-1].replace("-", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="((?://|https?://)[^"]+\.(?:jpg|webp)[^"]*)"', block)
            pic = pic_m.group(1) if pic_m else ""
            if pic.startswith("//"):
                pic = "https:" + pic
            dur_m = re.search(r'class="duration[^"]*">\s*([^<]+)<', block)
            seen.add(url)
            items.append({
                "vod_id": url,
                "vod_name": title,
                "vod_pic": pic,
                "vod_remarks": ("Porntrex " + (self._clean(dur_m.group(1)) if dur_m else "")).strip(),
            })
            if len(items) >= 60:
                break
        return items

    def _porntrex_direct(self, page, quality="1080"):
        headers = dict(self.HEADERS)
        headers["Accept-Language"] = "en-US,en;q=0.9"
        sess = self._session()
        r = sess.get(page, headers=headers, timeout=2.5)
        mp4 = [u for u in re.findall(r'https?://[^\s"\'<>]+\.mp4[^\s"\'<>]*', (r.text or "").replace("\\/", "/"))
               if "preview" not in u.lower() and "get_file" in u]
        if not mp4:
            return ""
        # 优先 720p（1080 太吃流量），没有就最高的
        pick = None
        for u in mp4:
            if "_" + quality + "p" in u:
                pick = u
        if not pick:
            pick = mp4[-1]
        h2 = dict(headers)
        h2["Referer"] = page
        h2["Range"] = "bytes=0-1023"
        rr = sess.get(pick, headers=h2, timeout=3, stream=True)
        final = rr.url
        rr.close()
        return final if final.startswith("http") else pick

    def _parse_ph(self, page_html):
        items, seen = [], set()
        for block in (page_html or "").split("pcVideoListItem")[1:]:
            m = re.search(r'href="(/view_video\.php\?viewkey=[^"]+)"[^>]*title="([^"]+)"', block)
            if not m:
                m2 = re.search(r'href="(/view_video\.php\?viewkey=[^"]+)"', block)
                if not m2:
                    continue
                path, title = m2.group(1), ""
            else:
                path, title = m.group(1), self._clean(m.group(2))
            if path in seen:
                continue
            if not title:
                alt = re.search(r'alt="([^"]+)"', block)
                title = self._clean(alt.group(1)) if alt else "Pornhub视频"
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'<img[^>]+src="(https?://[^"]+)"', block)
            pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
            dur_m = re.search(r'class="duration">\s*([^<]+)<', block)
            seen.add(path)
            items.append({
                "vod_id": "https://www.pornhub.com" + path.replace("&amp;", "&"),
                "vod_name": title,
                "vod_pic": pic,
                "vod_remarks": ("Pornhub " + (self._clean(dur_m.group(1)) if dur_m else "")).strip(),
            })
            if len(items) >= 60:
                break
        return items

    def _fetch_ph(self, url):
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
            "Referer": "https://www.pornhub.com/",
            "Accept-Language": "en-US,en;q=0.9",
        }
        try:
            r = self._session().get(url, headers=headers, timeout=2.5)
            return r.text or ""
        except Exception:
            return ""
