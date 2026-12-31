# -*- coding: utf-8 -*-
# 字幕测试源 subs_test (2026-12-31)：只测壳子能不能显示中文字幕，不含任何站点资源
import sys, json
from urllib.parse import quote
sys.path.append("..")
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider(object):
        pass
try:
    import requests
except Exception:
    requests = None

GH = "https://gh-proxy.com/https://raw.githubusercontent.com/shaoshuo2002/moreplay-agg/main/subs_test/"
SRT = GH + "subs_test_zh.srt"
VTT = GH + "subs_test_zh.vtt"
VTT_HLS = GH + "subs_test_zh_hls.vtt"
BBB = "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8"          # 大雄兔 720p HLS，无自带字幕
BBB_720 = "https://test-streams.mux.dev/x36xhzz/url_0/193039199_mp4_h264_aac_hd_7.m3u8"
APPLE = "https://devstreaming-cdn.apple.com/videos/streaming/examples/img_bipbop_adv_example_ts/master.m3u8"  # 苹果官方样片，HLS 里自带英文字幕轨
PIC = "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c5/Big_buck_bunny_poster_big.jpg/320px-Big_buck_bunny_poster_big.jpg"

ITEMS = [
    ("t1", "1 外挂SRT中文字幕(subs字段)", "看画面下方有没有“中文字幕测试 第N句”"),
    ("t2", "2 外挂VTT中文字幕(subs字段)", "同上，换成VTT格式"),
    ("t3", "3 HLS内嵌中文字幕轨(本地代理)", "字幕写进播放列表里，苹果播放器原生方式"),
    ("t4", "4 苹果官方样片(自带英文字幕轨)", "看壳子能不能显示/选择片源自带的字幕"),
    ("t5", "5 对照组：无字幕", "这条本来就不该有字幕"),
]


class Spider(BaseSpider):
    def getName(self):
        return "字幕测试"

    def init(self, extend=""):
        pass

    def homeContent(self, filter):
        return {"class": [{"type_id": "subs", "type_name": "字幕测试"}]}

    def homeVideoContent(self):
        return {"list": self._list()}

    def _list(self):
        return [{"vod_id": i, "vod_name": n, "vod_pic": PIC, "vod_remarks": "字幕测试"} for i, n, _ in ITEMS]

    def categoryContent(self, tid, pg, filter, extend):
        return {"list": self._list() if str(pg) == "1" else [], "page": int(pg), "pagecount": 1}

    def detailContent(self, ids):
        i = ids[0]
        n, d = [(x[1], x[2]) for x in ITEMS if x[0] == i][0]
        return {"list": [{"vod_id": i, "vod_name": n, "vod_pic": PIC, "vod_content": d,
                          "vod_play_from": "测试", "vod_play_url": "播放$" + i}]}

    def searchContent(self, key, quick, pg="1"):
        return {"list": []}

    def _proxy(self):
        p = ""
        if hasattr(self, "getProxyUrl"):
            try:
                p = self.getProxyUrl() or ""
            except Exception:
                p = ""
        if not p:
            p = "http://127.0.0.1:9978/proxy?do=py"
        if "siteKey=" not in p:
            p += ("&" if "?" in p else "?") + "siteKey=substest"
        return p

    def playerContent(self, flag, id, vipFlags):
        zh = {"name": "中文", "lang": "zh", "url": SRT, "format": "application/x-subrip"}
        if id == "t1":
            return {"parse": 0, "url": BBB, "subs": [zh]}
        if id == "t2":
            return {"parse": 0, "url": BBB, "subs": [{"name": "中文", "lang": "zh", "url": VTT, "format": "text/vtt"}]}
        if id == "t3":
            return {"parse": 0, "url": self._proxy() + "&type=master", "format": "application/x-mpegURL"}
        if id == "t4":
            return {"parse": 0, "url": APPLE}
        return {"parse": 0, "url": BBB}

    def localProxy(self, param):
        if isinstance(param, str):
            from urllib.parse import parse_qs
            param = {k: v[0] for k, v in parse_qs(param).items()}
        t = (param or {}).get("type")
        base = self._proxy()
        if t == "master":
            m = ("#EXTM3U\n#EXT-X-VERSION:3\n"
                 '#EXT-X-MEDIA:TYPE=SUBTITLES,GROUP-ID="subs",NAME="中文",LANGUAGE="zh",DEFAULT=YES,AUTOSELECT=YES,FORCED=NO,URI="%s"\n'
                 '#EXT-X-STREAM-INF:BANDWIDTH=2149280,RESOLUTION=1280x720,CODECS="mp4a.40.2,avc1.64001f",SUBTITLES="subs"\n%s\n') % (
                base + "&type=subpl", BBB_720)
            return [200, "application/vnd.apple.mpegurl", m]
        if t == "subpl":
            pl = ("#EXTM3U\n#EXT-X-VERSION:3\n#EXT-X-TARGETDURATION:600\n#EXT-X-MEDIA-SEQUENCE:0\n#EXT-X-PLAYLIST-TYPE:VOD\n"
                  "#EXTINF:600.0,\n%s\n#EXT-X-ENDLIST\n") % VTT_HLS
            return [200, "application/vnd.apple.mpegurl", pl]
        return [404, "text/plain", "unknown"]
