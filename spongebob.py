# 海绵宝宝 第一季到第十七季 TVBox源
import json, re
from urllib.parse import quote
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider:
        def fetch(self, url, headers=None):
            import requests
            return requests.get(url, headers=headers or {}, timeout=10)

class Spider(BaseSpider):
    API = "https://api.xinlangapi.com/xinlangapi.php/provide/vod/"
    HEADERS = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15"}
    CN = ["一","二","三","四","五","六","七","八","九","十","十一","十二","十三","十四","十五","十六","十七"]
    def getName(self): return "海绵宝宝1-17季"
    def init(self, extend=""): pass
    def _api(self, params):
        try:
            import requests
            return requests.get(self.API, params=params, headers=self.HEADERS, timeout=8).json()
        except Exception:
            return {}
    def _season_name(self, n): return "海绵宝宝 第%s季" % self.CN[n-1]
    def _find(self, n):
        name = self._season_name(n)
        for pg in (1,2):
            data = self._api({"ac":"list","wd":"海绵宝宝","pg":pg})
            for x in data.get("list",[]):
                if x.get("vod_name","").strip() == name:
                    return x
        return None
    def homeContent(self, filter):
        cats = [{"type_id": str(i), "type_name": "第%s季" % self.CN[i-1]} for i in range(1,18)]
        return {"class": cats, "list": self.homeVideoContent().get("list",[])}
    def homeVideoContent(self):
        return self.categoryContent("1","1",False,{})
    def categoryContent(self, tid, pg, filter, extend):
        try: n = int(tid)
        except Exception: n = 1
        x = self._find(n)
        if not x:
            return {"list":[],"page":1,"pagecount":1,"limit":60,"total":0}
        return {"list":[{"vod_id":str(x["vod_id"]),"vod_name":x["vod_name"],"vod_pic":x.get("vod_pic",""),"vod_remarks":"全集"}],"page":1,"pagecount":1,"limit":60,"total":1}
    def detailContent(self, ids):
        vid = ids[0] if ids else ""
        data = self._api({"ac":"detail","ids":vid})
        lst = data.get("list",[])
        if not lst: return {"list":[]}
        x = lst[0]
        froms = (x.get("vod_play_from") or "").split("$$$")
        urls = (x.get("vod_play_url") or "").split("$$$")
        # 优先 m3u8 线路
        idx = 0
        for i,f in enumerate(froms):
            if "m3u8" in f: idx = i
        return {"list":[{"vod_id":str(x["vod_id"]),"vod_name":x["vod_name"],"vod_pic":x.get("vod_pic",""),"vod_remarks":"","vod_content":x.get("vod_content",""),"vod_play_from":"海绵宝宝","vod_play_url":urls[idx] if idx < len(urls) else (urls[0] if urls else "")}]}
    def searchContent(self, key, quick, pg="1"):
        data = self._api({"ac":"list","wd":key,"pg":pg})
        vids = [{"vod_id":str(x["vod_id"]),"vod_name":x["vod_name"],"vod_pic":x.get("vod_pic",""),"vod_remarks":""} for x in data.get("list",[]) if "海绵宝宝" in x.get("vod_name","")]
        return {"list":vids,"page":1,"pagecount":1,"limit":60,"total":len(vids)}
    def playerContent(self, flag, id, vipFlags):
        return {"parse":0,"jx":0,"playUrl":"","url":id,"header":self.HEADERS}
