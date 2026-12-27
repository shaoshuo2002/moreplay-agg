# -*- coding: utf-8 -*-
# tv154海报再深修:真机Nikia/颜值高海报单张86-118KB大图无小档(实测_1.jpg404),切换列表等海报1.3秒=骨架屏等gh-proxy1-2秒+黑占位逐张出;改列表等海报上限0.65秒够半数0.35秒就出(预取已最高优先在飞,壳子请求加入在飞不重抓),海报24路并行当前页独占/下页6/后台1,进站后台预热暂停20秒不抢带宽,前3分组(Nikia/TEENXY/颜值)启动即预热大图,图片超时放宽单次(1.2,3)防真机失败重试翻倍,海报缓存600扩1500/映射4000不清零,下两页海报一并预取。画质/分类688/排序/资源不动。
# tv153海报+起播深修:实测直连海报单张中位约1.5秒/一页墙钟1-4.9秒且tv152直连图根本没预取,壳子切换分类冷启动逐张等CDN=慢主因;改全站海报走本地代理16路并行预取(当前页>下页>后台),当前页等齐/等够6张再出列表壳子拿缓存秒出,原图字节不变画质不动。播放去掉选档多抓一跳直接给master播放器自适应,预解析延后4秒改1秒,播放缓存180改420秒。分类688左边排序/资源不动。
# tv152海报深修:优先级调度(当前页>下页>后台预热,旧预取无优先级+排满直接丢弃=下滑海报冷串行等)+当前页海报并行齐了再出列表(预算1.1秒,旧列表先出壳子串行首图等1-2.7秒)+爱交海报纳入预取解密(旧没预取串行6.16秒)+进站后台预热只暂停6秒后低优先续跑预热所有站海报(旧永久取消切换站海报全冷)+Referer补全fi1-ph/ei-ph等漏网CDN+403不重试。翻页不卡死/分类688左边排序/海报画质不动。
# tv151翻页海报大修:分组默认定死首选分类翻页(旧3分类竞速3.5秒封顶返回空页=下滑卡死,中间后面MG站全中招)+上游空页不标结束自动重试/跳页补货+池子剩<4页提前预取下上游页+同分类翻页加锁防并发串池;海报全走本地代理16路并行预取本页+下页(壳子串行拿缓存秒出,画质同源图不动)。分类688左边排序不动。
import base64
import hashlib
import html as html_lib
import json
import random
import re
import string
import sys
import time
from urllib.parse import quote, urljoin
sys.path.append("..")
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider(object):
        def fetch(self, url, headers=None, **kw):
            import urllib.request
            req = urllib.request.Request(url, headers=headers or {})
            with urllib.request.urlopen(req, timeout=4) as r:
                class R(object):
                    pass
                o = R()
                o.text = r.read().decode("utf-8", "ignore")
                o.content = o.text.encode()
                o.url = url
                o.status_code = 200
                return o
        def log(self, *a):
            print(*a)
def _sort_cats(cats):
    asian = ("亚洲", "中国", "韩国", "日本", "泰国", "越南", "台湾", "香港", "菲律宾", "印尼", "马来西亚", "探花", "糖心", "天美", "蜜桃", "91制片厂", "麻豆", "饼干姐姐", "玩偶姐姐", "传媒")
    beauty = ("WOWGIRLS", "MetArt", "SexArt", "Hegre", "Femjoy", "Playboy", "Vixen", "X-Art",
              "Joymii", "高画质", "美女", "精选", "女神", "粉", "馒头", "大长腿", "身材", "白虎", "特写")
    variety = [c for c in cats if "综艺" in c[1]]  # 成人综艺/日本综艺放最后
    pool = [c for c in cats if c not in variety]
    a = [c for c in pool if any(k in c[1] for k in asian)]
    b = [c for c in pool if c not in a and any(k in c[1] for k in beauty)]
    rest = [c for c in pool if c not in a and c not in b]
    return [("nikia|recommend", "Nikia·推荐")] + a + b + rest + variety
class Spider(BaseSpider):
    HOST = "https://teenxy.com"
    UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
          "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    DUA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
           "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
    HEADERS = {"User-Agent": UA, "Referer": "https://teenxy.com/"}
    CATS = [
        ('aijiao|madouchuanmei', '爱交·麻豆传媒免费'),
        ('aijiao|tianmeichuanmei', '爱交·天美传媒免费'),
        ('aijiao|tangxin', '爱交·糖心Vlog免费'),
        ('aijiao|bingganjiejie', '爱交·饼干姐姐免费'),
        ('aijiao|hongkongdoll', '爱交·玩偶姐姐免费'),
        ('aijiao|guodongchuanmei', '爱交·果冻传媒免费'),
        ('aijiao|xingkongchuanmei', '爱交·星空传媒免费'),
        ('aijiao|jingdong', '爱交·精东传媒免费'),
        ('aijiao|91zhipianchang', '爱交·91制片厂免费'),
        ('aijiao|tag:探花', '爱交·探花免费'),
        ('aijiao|tag:按摩', '爱交·按摩免费'),
        ('xv|chinese massage', 'XVideos·按摩店搜索'),
        ('aijiao|tag:自拍', '爱交·自拍免费'),
        ('xv|asian selfie masturbation', 'XVideos·自拍搜索'),
        ('xnxx|Jelly Media', 'XNXX·天美免费搜索'),
        ('eporner|糖心', 'Eporner·糖心Vlog免费搜索'),
        ('eporner|玩偶姐姐', 'Eporner·玩偶姐姐免费搜索'),
        ('xv|麻豆', 'XVideos·麻豆免费搜索'),
        ('xnxx|madou', 'XNXX·麻豆免费搜索'),
        ('txxx|麻豆', 'TXXX·麻豆免费搜索'),
        ('upornia|麻豆', 'Upornia·麻豆免费搜索'),
        ('hdzog|麻豆', 'HDZog·麻豆免费搜索'),
        ('eporner|madou', 'Eporner·麻豆免费搜索'),
        ('xv|chinese webcam', 'XVideos·中国网红搜索'),
        ('xv|tanhua chinese', 'XVideos·探花搜索'),
        ('xv|chinese couple', 'XVideos·糖心搜索'),
        ('xv|Jelly Media', 'XVideos·天美免费搜索'),
        ('xv|chinese pink', 'XVideos·蜜桃搜索'),
        ('xv|91CM', 'XVideos·91制片厂搜索'),
        ('teenxy|asian-porn', 'TEENXY·🌏亚洲'),
        ('teenxy|russian-porno', 'TEENXY·🇷🇺俄罗斯'),
        ('teenxy|couple', 'TEENXY·双人'),
        ('teenxy|lesbians', 'TEENXY·女同'),
        ('teenxy|beautiful', 'TEENXY·精选'),
        ('teenxy|search/blonde%20beautiful', 'TEENXY·金发美女搜索'),
        ('teenxy|search/brunette%20beautiful', 'TEENXY·黑发美女搜索'),
        ('teenxy|search/WOWGIRLS', 'TEENXY·WOWGIRLS高画质搜索'),
        ('xv|femjoy', 'XVideos·Femjoy搜索'),
        ('xv|playboy', 'XVideos·Playboy搜索'),
        ('teenxy|search/Vixen', 'TEENXY·Vixen搜索'),
        ('teenxy|search/X-Art', 'TEENXY·X-Art搜索'),
        ('teenxy|search/Joymii', 'TEENXY·Joymii搜索'),
        ('teenxy|search/21Naturals', 'TEENXY·21Naturals搜索'),
        ('teenxy|search/Bellesa', 'TEENXY·Bellesa搜索'),
        ('teenxy|search/Nubiles', 'TEENXY·Nubiles搜索'),
        ('teenxy|search/female masturbation', 'TEENXY·自慰搜索'),
        ('teenxy|search/Twistys', 'TEENXY·Twistys搜索'),
        ('teenxy|search/Brazzers', 'TEENXY·Brazzers搜索'),
        ('teenxy|search/Tushy', 'TEENXY·Tushy搜索'),
        ('teenxy|search/Blacked', 'TEENXY·Blacked搜索'),
        ('teenxy|search/Mofos', 'TEENXY·Mofos搜索'),
        ('teenxy|search/blonde', 'TEENXY·金发搜索'),
        ('teenxy|search/brunette', 'TEENXY·黑发搜索'),
        ('xv|mpl studios', 'XVideos·MPL搜索'),
        ('xv|pink pussy hd', 'XVideos·粉逼高清搜索'),
        ('xv|trans man pussy', 'XVideos·男生带逼搜索'),
        ('xv|korean girl', 'XVideos·韩国'),
        ('xv|japanese', 'XVideos·日本'),
        ('xv|thai', 'XVideos·泰国'),
        ('xv|vietnamese', 'XVideos·越南'),
        ('xv|indian girl', 'XVideos·印度'),
        ('xv|ukrainian', 'XVideos·乌克兰'),
        ('xv|american', 'XVideos·美国'),
        ('xv|british', 'XVideos·英国'),
        ('xv|french', 'XVideos·法国'),
        ('xv|german', 'XVideos·德国'),
        ('xv|italian', 'XVideos·意大利'),
        ('xv|spanish', 'XVideos·西班牙'),
        ('xv|brazilian', 'XVideos·巴西'),
        ('xv|latina', 'XVideos·拉丁'),
        ('xv|arab', 'XVideos·阿拉伯'),
        ('xv|turkish', 'XVideos·土耳其'),
        ('xv|canadian', 'XVideos·加拿大'),
        ('xv|australian', 'XVideos·澳大利亚'),
        ('xv|polish', 'XVideos·波兰'),
        ('xv|czech', 'XVideos·捷克'),
        ('xv|hungarian', 'XVideos·匈牙利'),
        ('xv|romanian', 'XVideos·罗马尼亚'),
        ('xv|bulgarian', 'XVideos·保加利亚'),
        ('xv|greek', 'XVideos·希腊'),
        ('xv|portuguese', 'XVideos·葡萄牙'),
        ('xv|dutch', 'XVideos·荷兰'),
        ('xv|swedish', 'XVideos·瑞典'),
        ('xv|norwegian girl', 'XVideos·挪威'),
        ('xv|denmark', 'XVideos·丹麦'),
        ('xv|finnish', 'XVideos·芬兰'),
        ('xv|mexican', 'XVideos·墨西哥'),
        ('xv|colombian', 'XVideos·哥伦比亚'),
        ('xv|argentinian', 'XVideos·阿根廷'),
        ('xv|chilean', 'XVideos·智利'),
        ('xv|peruvian', 'XVideos·秘鲁'),
        ('xv|filipina', 'XVideos·菲律宾'),
        ('xv|indonesian', 'XVideos·印尼'),
        ('xv|malaysian', 'XVideos·马来西亚'),
        ('xv|taiwanese girl', 'XVideos·台湾'),
        ('xv|hong kong girl', 'XVideos·香港'),
        ('xv|asian long legs', 'XVideos·亚洲大长腿'),
        ('xv|asian model', 'XVideos·亚洲'),
        ('xv|home', 'XVideos·首页全部'),
        ('xv|russian', 'XVideos·俄罗斯'),
        ('xv|standing carry', 'XVideos·站着抱起搜索'),
        ('xv|standing', 'XVideos·站着高难度搜索'),
        ('ph|search/onlyfans', 'Pornhub·OnlyFans'),
        ('ph|search/fansly', 'Pornhub·Fansly'),
        ('xv|brazzers', 'XVideos·Brazzers搜索'),
        ('xv|vixen', 'XVideos·Vixen搜索'),
        ('xv|manyvids', 'XVideos·ManyVids搜索'),
        ('xv|jk uniform cosplay', 'XVideos·JK制服搜索'),
        ('xv|black stockings', 'XVideos·黑丝搜索'),
        ('xv|european pink pussy', 'XVideos·欧洲'),
        ('xv|shemale', 'XVideos·人妖搜索'),
        ('xv|trans girl', 'XVideos·变性搜索'),
        ('xv|trans man', 'XVideos·变性男生搜索'),
        ('xv|masturbation', 'XVideos·自慰搜索'),
        ('xv|futanari', 'XVideos·双性人搜索'),
        ('xv|gay', 'XVideos·男同搜索'),
        ('xv|viv thomas', 'XVideos·VivThomas搜索'),
        ('xv|metart x', 'XVideos·MetArtX搜索'),
        ('xv|the life erotic', 'XVideos·LifeErotic搜索'),
        ('xv|rylsky art', 'XVideos·Rylsky搜索'),
        ('xv|chinese subtitles', 'XVideos·中文字幕搜索'),
        ('xv|pink pussy masturbation', 'XVideos·粉逼扣逼搜索'),
        ('xv|digital desire', 'XVideos·DigitalDesire搜索'),
        ('xv|ftv girls', 'XVideos·FTVGirls搜索'),
        ('xv|erika lust', 'XVideos·ErikaLust搜索'),
        ('xv|slayed lesbian', 'XVideos·Slayed搜索'),
        ('xv|girlfriends films', 'XVideos·Girlfriends搜索'),
        ('xv|new sensations', 'XVideos·NewSensations搜索'),
        ('xv|elegant angel', 'XVideos·ElegantAngel搜索'),
        ('xv|xl girls', 'XVideos·XLGirls搜索'),
        ('xv|reality kings', 'XVideos·RealityKings搜索'),
        ('xv|naughty america', 'XVideos·NaughtyAmerica搜索'),
        ('xv|bang bros', 'XVideos·BangBros搜索'),
        ('xv|jules jordan', 'XVideos·JulesJordan搜索'),
        ('xv|fake taxi', 'XVideos·FakeTaxi搜索'),
        ('xv|pink pussy close up', 'XVideos·特写搜索'),
        ('xv|puffy pink pussy closeup', 'XVideos·馒头特写搜索'),
        ('xv|asian pink pussy close up', 'XVideos·亚洲特写搜索'),
        ('xv|shaved pink pussy', 'XVideos·白虎搜索'),
        ('xv|evil angel', 'XVideos·EvilAngel搜索'),
        ('xv|digital playground', 'XVideos·DigitalPlayground搜索'),
        ('xv|wicked pictures', 'XVideos·Wicked搜索'),
        ('xv|mile high', 'XVideos·MileHigh搜索'),
        ('xv|blacked raw', 'XVideos·BlackedRaw搜索'),
        ('xv|tushy raw', 'XVideos·TushyRaw搜索'),
        ('xv|adult game show', 'XVideos·成人综艺搜索'),
        ('xv|japanese game show', 'XVideos·日本综艺搜索'),
        ('xv|naked news', 'XVideos·裸体新闻搜索'),
        ('xv|strip game show', 'XVideos·脱衣综艺搜索'),
        ('xv|mutual masturbation', 'XVideos·互相自慰搜索'),
        ('xv|chaturbate', 'XVideos·Chaturbate回放搜索'),
        ('xv|asian camgirl goddess', 'XVideos·亚洲主播女神搜索'),
        ('xv|stripchat asian goddess', 'XVideos·Stripchat搜索'),
        ('xv|puffy pussy', 'XVideos·馒头搜索'),
        ('xv|spankbang pink', 'XVideos·SpankBang搜索'),
        ('xv|european model', 'XVideos·欧美'),
        ('xv|lesbian two girls', 'XVideos·女女搜索'),
        ('xnxx|home', 'XNXX·热门趋势'),
        ('xnxx|asian', 'XNXX·亚洲'),
        ('porntrex|latest-updates', 'Porntrex·最新'),
        ('porntrex|categories/asian', 'Porntrex·亚洲'),
        ('porntrex|search/Nikia', 'Porntrex·Nikia搜索'),
        ('porntrex|categories/shemale', 'Porntrex·人妖'),
        ('ph|mv', 'Pornhub·热门趋势'),
        ('ph|asian', 'Pornhub·亚洲'),
        ('xv|hq porner', 'XVideos·HQPorner搜索'),
        ('elitebabes|new', 'EliteBabes·全部最新'),
        ('elitebabes|asian', 'EliteBabes·亚洲搜索'),
        ('teenxy|search/UltraFilms', 'TEENXY·UltraFilms搜索'),
        ('teenxy|new', 'TEENXY·全部最新'),
        ('teenxy|best', 'TEENXY·热门趋势'),
        ('teenxy|amateur-porn', 'TEENXY·素人'),
        ('teenxy|skinny', 'TEENXY·瘦'),
        ('teenxy|smalltits', 'TEENXY·小胸'),
        ('teenxy|anal', 'TEENXY·肛交'),
        ('teenxy|blowjobs', 'TEENXY·口交'),
        ('teenxy|american-porn', 'TEENXY·🇺🇸美国'),
        ('teenxy|ass-licking', 'TEENXY·舔臀'),
        ('teenxy|big-beautiful-woman', 'TEENXY·丰满'),
        ('teenxy|bdsm', 'TEENXY·BDSM'),
        ('teenxy|babe', 'TEENXY·美女'),
        ('teenxy|bathroom', 'TEENXY·浴室'),
        ('teenxy|beach', 'TEENXY·海滩'),
        ('teenxy|best-friend', 'TEENXY·闺蜜'),
        ('teenxy|big-ass', 'TEENXY·大屁股'),
        ('teenxy|big-black-cock', 'TEENXY·黑人大鸡吧'),
        ('teenxy|big-cock', 'TEENXY·大鸡吧'),
        ('teenxy|bigtits', 'TEENXY·大胸'),
        ('teenxy|big-white-cock', 'TEENXY·白人大鸡吧'),
        ('teenxy|black-porn', 'TEENXY·黑人专区'),
        ('teenxy|blonde-with-big-tits', 'TEENXY·金发大胸'),
        ('teenxy|bondage', 'TEENXY·捆绑'),
        ('teenxy|brazil-porno', 'TEENXY·🇧🇷巴西'),
        ('teenxy|british-porn', 'TEENXY·🇬🇧英国'),
        ('teenxy|brunette-with-big-tits', 'TEENXY·黑发大胸'),
        ('teenxy|brutal', 'TEENXY·粗暴'),
        ('teenxy|bustygirls', 'TEENXY·丰满女'),
        ('teenxy|fuck-in-car', 'TEENXY·车震'),
        ('teenxy|casting', 'TEENXY·试镜'),
        ('teenxy|chubby', 'TEENXY·微胖'),
        ('teenxy|close-up', 'TEENXY·特写'),
        ('teenxy|clothed', 'TEENXY·穿衣'),
        ('teenxy|compilation', 'TEENXY·合集'),
        ('teenxy|cosplay', 'TEENXY·Cosplay'),
        ('teenxy|cougar', 'TEENXY·熟女姐姐'),
        ('teenxy|creampie', 'TEENXY·中出'),
        ('teenxy|cuckold', 'TEENXY·绿帽'),
        ('teenxy|doggystyle', 'TEENXY·后入'),
        ('teenxy|ebony', 'TEENXY·黑人'),
        ('teenxy|fetish', 'TEENXY·恋物'),
        ('teenxy|fingering', 'TEENXY·扣逼'),
        ('teenxy|gangbang', 'TEENXY·群交'),
        ('teenxy|interracial', 'TEENXY·跨种族'),
        ('teenxy|japanese-porn', 'TEENXY·🇯🇵日本'),
        ('teenxy|lingerie', 'TEENXY·内衣'),
        ('teenxy|massage', 'TEENXY·按摩'),
        ('teenxy|milf', 'TEENXY·熟女'),
        ('teenxy|orgasm', 'TEENXY·高潮'),
        ('teenxy|outdoor', 'TEENXY·户外'),
        ('teenxy|petite', 'TEENXY·娇小'),
        ('teenxy|pov', 'TEENXY·POV'),
        ('teenxy|public', 'TEENXY·公共场所'),
        ('teenxy|redhead', 'TEENXY·红发'),
        ('teenxy|shower', 'TEENXY·淋浴'),
        ('teenxy|stockings', 'TEENXY·丝袜'),
        ('teenxy|threesome', 'TEENXY·三人'),
        ('teenxy|uniform', 'TEENXY·制服'),
        ('teenxy|voyeur', 'TEENXY·偷窥'),
        ('teenxy|wife', 'TEENXY·人妻'),
        ('teenxy|pussy-licking', 'TEENXY·舔逼'),
        ('teenxy|indian-porn', 'TEENXY·🇮🇳印度'),
        ('teenxy|hard', 'TEENXY·硬核'),
        ('teenxy|female-masturbation', 'TEENXY·女生自慰'),
        ('teenxy|solo-girls', 'TEENXY·女生单人'),
        ('teenxy|bald-pussies', 'TEENXY·白虎'),
        ('teenxy|handjobs', 'TEENXY·手活'),
        ('xnxx|all', 'XNXX·全部搜索'),
        ('ph|new', 'Pornhub·最新'),
        ('youporn|new', 'YouPorn·首页全部'),
        ('youporn|asian', 'YouPorn·亚洲'),
        ('redtube|new', 'RedTube·全部最新'),
        ('redtube|asian', 'RedTube·亚洲'),
        ('tube8|new', 'Tube8·全部最新'),
        ('tube8|asian', 'Tube8·亚洲'),
        ('eporner|new', 'Eporner·首页全部'),
        ('eporner|asian', 'Eporner·亚洲'),
        ('pornone|new', 'PornOne·首页全部'),
        ('pornone|asian', 'PornOne·亚洲'),
        ('xhamster|new', 'xHamster·全部最新'),
        ('xhamster|asian', 'xHamster·亚洲'),
        ('txxx|new', 'TXXX·全部最新'),
        ('txxx|asian', 'TXXX·亚洲'),
        ('thumbzilla|new', 'Thumbzilla·首页全部'),
        ('sunporno|new', 'SunPorno·热门趋势'),
        ('sunporno|asian', 'SunPorno·亚洲'),
        ('empflix|new', 'EmpFlix·精选'),
        ('pornzog|new', 'PornZog·最新'),
        ('pornzog|asian', 'PornZog·亚洲'),
        ('rule34|new', 'Rule34Video·全部最新'),
        ('rule34|asian', 'Rule34Video·亚洲'),
        ('hclips|new', 'HClips·全部最新'),
        ('hclips|asian', 'HClips·亚洲'),
        ('upornia|new', 'Upornia·全部最新'),
        ('upornia|asian', 'Upornia·亚洲'),
        ('hdzog|new', 'HDZog·全部最新'),
        ('hdzog|asian', 'HDZog·亚洲'),
        ('youporn|japanese', 'YouPorn·日本'),
        ('youporn|korean', 'YouPorn·韩国'),
        ('youporn|russian', 'YouPorn·俄罗斯'),
        ('youporn|lesbian', 'YouPorn·女同'),
        ('redtube|japanese', 'RedTube·日本'),
        ('redtube|korean', 'RedTube·韩国'),
        ('redtube|russian', 'RedTube·俄罗斯'),
        ('redtube|lesbian', 'RedTube·女同'),
        ('tube8|japanese', 'Tube8·日本'),
        ('tube8|korean', 'Tube8·韩国'),
        ('tube8|russian', 'Tube8·俄罗斯'),
        ('tube8|lesbian', 'Tube8·女同'),
        ('eporner|japanese', 'Eporner·日本'),
        ('eporner|korean', 'Eporner·韩国'),
        ('eporner|russian', 'Eporner·俄罗斯'),
        ('eporner|lesbian', 'Eporner·女同'),
        ('pornone|japanese', 'PornOne·日本'),
        ('pornone|korean', 'PornOne·韩国'),
        ('pornone|russian', 'PornOne·俄罗斯'),
        ('pornone|lesbian', 'PornOne·女同'),
        ('xhamster|japanese', 'xHamster·日本'),
        ('xhamster|korean', 'xHamster·韩国'),
        ('xhamster|russian', 'xHamster·俄罗斯'),
        ('xhamster|lesbian', 'xHamster·女同'),
        ('txxx|japanese', 'TXXX·日本'),
        ('txxx|korean', 'TXXX·韩国'),
        ('txxx|russian', 'TXXX·俄罗斯'),
        ('txxx|lesbian', 'TXXX·女同'),
        ('pornzog|japanese', 'PornZog·日本'),
        ('pornzog|korean', 'PornZog·韩国'),
        ('pornzog|russian', 'PornZog·俄罗斯'),
        ('pornzog|lesbian', 'PornZog·女同'),
        ('rule34|japanese', 'Rule34Video·日本'),
        ('rule34|korean', 'Rule34Video·韩国'),
        ('rule34|russian', 'Rule34Video·俄罗斯'),
        ('rule34|lesbian', 'Rule34Video·女同'),
        ('hclips|japanese', 'HClips·日本'),
        ('hclips|korean', 'HClips·韩国'),
        ('hclips|russian', 'HClips·俄罗斯'),
        ('hclips|lesbian', 'HClips·女同'),
        ('upornia|japanese', 'Upornia·日本'),
        ('upornia|korean', 'Upornia·韩国'),
        ('upornia|russian', 'Upornia·俄罗斯'),
        ('upornia|lesbian', 'Upornia·女同'),
        ('hdzog|japanese', 'HDZog·日本'),
        ('hdzog|korean', 'HDZog·韩国'),
        ('hdzog|russian', 'HDZog·俄罗斯'),
        ('hdzog|lesbian', 'HDZog·女同'),
        ('thumbzilla|asian', 'Thumbzilla·亚洲'),
        ('thumbzilla|japanese', 'Thumbzilla·日本'),
        ('thumbzilla|korean', 'Thumbzilla·韩国'),
        ('thumbzilla|russian', 'Thumbzilla·俄罗斯'),
        ('thumbzilla|lesbian', 'Thumbzilla·女同'),
        ('sunporno|japanese', 'SunPorno·日本'),
        ('sunporno|korean', 'SunPorno·韩国'),
        ('sunporno|russian', 'SunPorno·俄罗斯'),
        ('empflix|asian', 'EmpFlix·亚洲'),
        ('empflix|japanese', 'EmpFlix·日本'),
        ('empflix|korean', 'EmpFlix·韩国'),
        ('empflix|russian', 'EmpFlix·俄罗斯'),
        ('empflix|lesbian', 'EmpFlix·女同'),
        ('elitebabes|korean', 'EliteBabes·韩国搜索'),
        ('elitebabes|lesbian', 'EliteBabes·女同搜索'),
        ('beeg|index', 'Beeg·首页全部'),
        ('beeg|asian', 'Beeg·亚洲'),
        ('beeg|japanese', 'Beeg·日本'),
        ('beeg|korean', 'Beeg·韩国'),
        ('beeg|russian', 'Beeg·俄罗斯'),
        ('beeg|lesbian', 'Beeg·女同'),
        ('beeg|chinese', 'Beeg·中国'),
        ('beeg|thai', 'Beeg·泰国'),
        ('beeg|pink', 'Beeg·粉逼'),
        ('beeg|milf', 'Beeg·熟女'),
        ('cb|all', 'Chaturbate·直播·全部'),
        ('cb|asia', 'Chaturbate·直播·亚洲'),
        ('cb|asia_female', 'Chaturbate·直播·亚洲女'),
        ('cb|chinese', 'Chaturbate·直播·中国'),
        ('cb|female', 'Chaturbate·直播·女'),
        ('cb|couple', 'Chaturbate·直播·情侣'),
        ('cb|trans', 'Chaturbate·直播·变性'),
        ('sc|all', 'Stripchat·直播·全部'),
        ('sc|chinese', 'Stripchat·直播·中国'),
        ('sc|asia', 'Stripchat·直播·亚洲'),
        ('sc|couple', 'Stripchat·直播·情侣'),
        ('sc|trans', 'Stripchat·直播·变性'),
        ('sunporno|lesbian', 'SunPorno·女同'),
        ('ph|search/japanese', 'Pornhub·日本'),
        ('ph|search/korean', 'Pornhub·韩国'),
        ('ph|search/russian', 'Pornhub·俄罗斯'),
        ('ph|search/lesbian', 'Pornhub·女同'),
        ('xnxx|japanese', 'XNXX·日本'),
        ('xnxx|korean', 'XNXX·韩国'),
        ('xnxx|russian', 'XNXX·俄罗斯'),
        ('xnxx|lesbian', 'XNXX·女同'),
        ('xnxx|chinese', 'XNXX·中国'),
        ('xnxx|thai', 'XNXX·泰国'),
        ('xnxx|indian', 'XNXX·印度'),
        ('xnxx|latina', 'XNXX·拉丁'),
        ('xnxx|milf', 'XNXX·熟女'),
        ('xnxx|shemale', 'XNXX·人妖'),
        ('xnxx|cosplay', 'XNXX·Cosplay'),
        ('xnxx|stockings', 'XNXX·丝袜'),
        ('xnxx|masturbation', 'XNXX·自慰'),
        ('youporn|thai', 'YouPorn·泰国'),
        ('youporn|indian', 'YouPorn·印度'),
        ('youporn|latina', 'YouPorn·拉丁'),
        ('youporn|ebony', 'YouPorn·黑人'),
        ('youporn|milf', 'YouPorn·熟女'),
        ('youporn|amateur', 'YouPorn·素人'),
        ('youporn|masturbation', 'YouPorn·自慰'),
        ('youporn|transgender', 'YouPorn·变性'),
        ('youporn|cosplay', 'YouPorn·Cosplay'),
        ('youporn|webcam', 'YouPorn·主播'),
        ('redtube|chinese', 'RedTube·中国'),
        ('redtube|blonde', 'RedTube·金发'),
        ('redtube|thai', 'RedTube·泰国'),
        ('redtube|indian', 'RedTube·印度'),
        ('redtube|latina', 'RedTube·拉丁'),
        ('redtube|ebony', 'RedTube·黑人'),
        ('redtube|milf', 'RedTube·熟女'),
        ('redtube|amateur', 'RedTube·素人'),
        ('redtube|masturbation', 'RedTube·自慰'),
        ('redtube|transgender', 'RedTube·变性'),
        ('redtube|cosplay', 'RedTube·Cosplay'),
        ('redtube|webcam', 'RedTube·主播'),
        ('tube8|chinese', 'Tube8·中国'),
        ('tube8|blonde', 'Tube8·金发'),
        ('tube8|thai', 'Tube8·泰国'),
        ('tube8|indian', 'Tube8·印度'),
        ('tube8|latina', 'Tube8·拉丁'),
        ('tube8|ebony', 'Tube8·黑人'),
        ('tube8|milf', 'Tube8·熟女'),
        ('tube8|amateur', 'Tube8·素人'),
        ('tube8|masturbation', 'Tube8·自慰'),
        ('tube8|transgender', 'Tube8·变性'),
        ('tube8|cosplay', 'Tube8·Cosplay'),
        ('tube8|webcam', 'Tube8·主播'),
        ('thumbzilla|chinese', 'Thumbzilla·中国'),
        ('thumbzilla|thai', 'Thumbzilla·泰国'),
        ('thumbzilla|indian', 'Thumbzilla·印度'),
        ('thumbzilla|latina', 'Thumbzilla·拉丁'),
        ('thumbzilla|ebony', 'Thumbzilla·黑人'),
        ('thumbzilla|blonde', 'Thumbzilla·金发'),
        ('thumbzilla|milf', 'Thumbzilla·熟女'),
        ('thumbzilla|amateur', 'Thumbzilla·素人'),
        ('thumbzilla|cosplay', 'Thumbzilla·Cosplay'),
        ('thumbzilla|webcam', 'Thumbzilla·主播'),
        ('thumbzilla|bigass', 'Thumbzilla·大屁股'),
        ('thumbzilla|small-tits', 'Thumbzilla·小胸'),
        ('thumbzilla|threesome', 'Thumbzilla·三人'),
        ('thumbzilla|pussy-licking', 'Thumbzilla·舔逼'),
        ('eporner|tag:chinese', 'Eporner·中国'),
        ('eporner|tag:thai', 'Eporner·泰国'),
        ('eporner|tag:indian', 'Eporner·印度'),
        ('eporner|tag:latina', 'Eporner·拉丁'),
        ('eporner|tag:pinay', 'Eporner·菲律宾'),
        ('eporner|ebony', 'Eporner·黑人'),
        ('eporner|shemale', 'Eporner·人妖'),
        ('eporner|pregnant', 'Eporner·孕妇'),
        ('eporner|cosplay', 'Eporner·Cosplay'),
        ('eporner|webcam', 'Eporner·主播'),
        ('eporner|blonde', 'Eporner·金发'),
        ('eporner|uniform', 'Eporner·制服'),
        ('pornone|chinese', 'PornOne·中国'),
        ('pornone|thai', 'PornOne·泰国'),
        ('pornone|indian', 'PornOne·印度'),
        ('pornone|latina', 'PornOne·拉丁'),
        ('pornone|ebony', 'PornOne·黑人'),
        ('pornone|blonde', 'PornOne·金发'),
        ('pornone|milf', 'PornOne·熟女'),
        ('pornone|amateur', 'PornOne·素人'),
        ('pornone|shemale', 'PornOne·人妖'),
        ('pornone|pregnant', 'PornOne·孕妇'),
        ('pornone|cosplay', 'PornOne·Cosplay'),
        ('pornone|onlyfans', 'PornOne·OnlyFans'),
        ('pornone|stockings', 'PornOne·丝袜'),
        ('pornone|massage', 'PornOne·按摩'),
        ('xhamster|chinese', 'xHamster·中国'),
        ('xhamster|indian', 'xHamster·印度'),
        ('xhamster|latina', 'xHamster·拉丁'),
        ('xhamster|black', 'xHamster·黑人'),
        ('xhamster|blonde', 'xHamster·金发'),
        ('xhamster|milf', 'xHamster·熟女'),
        ('xhamster|amateur', 'xHamster·素人'),
        ('xhamster|futanari', 'xHamster·双性人'),
        ('xhamster|pregnant', 'xHamster·孕妇'),
        ('xhamster|cosplay', 'xHamster·Cosplay'),
        ('xhamster|stockings', 'xHamster·丝袜'),
        ('xhamster|uncensored', 'xHamster·无码'),
        ('sunporno|chinese', 'SunPorno·中国'),
        ('sunporno|thai', 'SunPorno·泰国'),
        ('sunporno|indian', 'SunPorno·印度'),
        ('sunporno|latina', 'SunPorno·拉丁'),
        ('sunporno|ebony', 'SunPorno·黑人'),
        ('sunporno|blonde', 'SunPorno·金发'),
        ('sunporno|milf', 'SunPorno·熟女'),
        ('sunporno|amateur', 'SunPorno·素人'),
        ('sunporno|shemale', 'SunPorno·人妖'),
        ('sunporno|pregnant', 'SunPorno·孕妇'),
        ('sunporno|cosplay', 'SunPorno·Cosplay'),
        ('sunporno|stockings', 'SunPorno·丝袜'),
        ('sunporno|massage', 'SunPorno·按摩'),
        ('empflix|chinese', 'EmpFlix·中国'),
        ('empflix|thai', 'EmpFlix·泰国'),
        ('empflix|indian', 'EmpFlix·印度'),
        ('empflix|latina', 'EmpFlix·拉丁'),
        ('empflix|ebony', 'EmpFlix·黑人'),
        ('empflix|blonde', 'EmpFlix·金发'),
        ('empflix|milf', 'EmpFlix·熟女'),
        ('empflix|amateur', 'EmpFlix·素人'),
        ('empflix|shemale', 'EmpFlix·人妖'),
        ('empflix|cosplay', 'EmpFlix·Cosplay'),
        ('empflix|webcam', 'EmpFlix·主播'),
        ('empflix|stockings', 'EmpFlix·丝袜'),
        ('empflix|massage', 'EmpFlix·按摩'),
        ('pornzog|chinese', 'PornZog·中国'),
        ('pornzog|thai', 'PornZog·泰国'),
        ('pornzog|indian', 'PornZog·印度'),
        ('pornzog|latina', 'PornZog·拉丁'),
        ('pornzog|ebony', 'PornZog·黑人'),
        ('pornzog|blonde', 'PornZog·金发'),
        ('pornzog|milf', 'PornZog·熟女'),
        ('pornzog|amateur', 'PornZog·素人'),
        ('pornzog|futanari', 'PornZog·双性人'),
        ('pornzog|pregnant', 'PornZog·孕妇'),
        ('pornzog|cosplay', 'PornZog·Cosplay'),
        ('pornzog|pink-pussy', 'PornZog·粉逼'),
        ('pornzog|close-up', 'PornZog·特写'),
        ('pornzog|ukrainian', 'PornZog·乌克兰'),
        ('rule34|futanari', 'Rule34Video·双性人'),
        ('rule34|yuri', 'Rule34Video·百合'),
        ('rule34|milf', 'Rule34Video·熟女'),
        ('rule34|cosplay', 'Rule34Video·Cosplay'),
        ('rule34|creampie', 'Rule34Video·中出'),
        ('rule34|anal', 'Rule34Video·肛交'),
        ('rule34|maid', 'Rule34Video·女仆'),
        ('rule34|nurse', 'Rule34Video·护士'),
        ('rule34|pregnant', 'Rule34Video·孕妇'),
        ('rule34|stockings', 'Rule34Video·丝袜'),
        ('rule34|tentacles', 'Rule34Video·触手'),
        ('rule34|uncensored', 'Rule34Video·无码'),
        ('rule34|ahegao', 'Rule34Video·阿嘿颜'),
        ('elitebabes|blonde', 'EliteBabes·金发搜索'),
        ('elitebabes|brunette', 'EliteBabes·黑发搜索'),
        ('elitebabes|lingerie', 'EliteBabes·内衣搜索'),
        ('elitebabes|stockings', 'EliteBabes·丝袜搜索'),
        ('elitebabes|cosplay', 'EliteBabes·Cosplay搜索'),
        ('elitebabes|petite', 'EliteBabes·娇小搜索'),
        ('elitebabes|solo', 'EliteBabes·单人搜索'),
        ('elitebabes|milf', 'EliteBabes·熟女搜索'),
        ('elitebabes|chinese', 'EliteBabes·中国搜索'),
        ('elitebabes|indian', 'EliteBabes·印度搜索'),
        ('elitebabes|latina', 'EliteBabes·拉丁搜索'),
        ('txxx|chinese', 'TXXX·中国'),
        ('txxx|thai', 'TXXX·泰国'),
        ('txxx|indian', 'TXXX·印度'),
        ('txxx|latina', 'TXXX·拉丁'),
        ('txxx|ebony', 'TXXX·黑人'),
        ('txxx|blonde', 'TXXX·金发'),
        ('txxx|milf', 'TXXX·熟女'),
        ('txxx|amateur', 'TXXX·素人'),
        ('txxx|shemale', 'TXXX·人妖'),
        ('txxx|cosplay', 'TXXX·Cosplay'),
        ('txxx|webcam', 'TXXX·主播'),
        ('txxx|onlyfans', 'TXXX·OnlyFans'),
        ('txxx|stockings', 'TXXX·丝袜'),
        ('txxx|massage', 'TXXX·按摩'),
        ('hclips|chinese', 'HClips·中国'),
        ('hclips|thai', 'HClips·泰国'),
        ('hclips|indian', 'HClips·印度'),
        ('hclips|latina', 'HClips·拉丁'),
        ('hclips|ebony', 'HClips·黑人'),
        ('hclips|blonde', 'HClips·金发'),
        ('hclips|milf', 'HClips·熟女'),
        ('hclips|amateur', 'HClips·素人'),
        ('hclips|shemale', 'HClips·人妖'),
        ('hclips|cosplay', 'HClips·Cosplay'),
        ('hclips|webcam', 'HClips·主播'),
        ('hclips|onlyfans', 'HClips·OnlyFans'),
        ('hclips|stockings', 'HClips·丝袜'),
        ('hclips|massage', 'HClips·按摩'),
        ('upornia|chinese', 'Upornia·中国'),
        ('upornia|thai', 'Upornia·泰国'),
        ('upornia|indian', 'Upornia·印度'),
        ('upornia|latina', 'Upornia·拉丁'),
        ('upornia|ebony', 'Upornia·黑人'),
        ('upornia|blonde', 'Upornia·金发'),
        ('upornia|milf', 'Upornia·熟女'),
        ('upornia|amateur', 'Upornia·素人'),
        ('upornia|shemale', 'Upornia·人妖'),
        ('upornia|cosplay', 'Upornia·Cosplay'),
        ('upornia|webcam', 'Upornia·主播'),
        ('upornia|onlyfans', 'Upornia·OnlyFans'),
        ('upornia|stockings', 'Upornia·丝袜'),
        ('upornia|massage', 'Upornia·按摩'),
        ('hdzog|chinese', 'HDZog·中国'),
        ('hdzog|thai', 'HDZog·泰国'),
        ('hdzog|indian', 'HDZog·印度'),
        ('hdzog|latina', 'HDZog·拉丁'),
        ('hdzog|ebony', 'HDZog·黑人'),
        ('hdzog|blonde', 'HDZog·金发'),
        ('hdzog|milf', 'HDZog·熟女'),
        ('hdzog|amateur', 'HDZog·素人'),
        ('hdzog|shemale', 'HDZog·人妖'),
        ('hdzog|cosplay', 'HDZog·Cosplay'),
        ('hdzog|webcam', 'HDZog·主播'),
        ('hdzog|onlyfans', 'HDZog·OnlyFans'),
        ('hdzog|stockings', 'HDZog·丝袜'),
        ('hdzog|massage', 'HDZog·按摩'),
        ('ph|search/chinese', 'Pornhub·中国'),
        ('ph|search/thai', 'Pornhub·泰国'),
        ('ph|search/indian', 'Pornhub·印度'),
        ('ph|search/latina', 'Pornhub·拉丁'),
        ('ph|search/milf', 'Pornhub·熟女'),
        ('ph|search/amateur', 'Pornhub·素人'),
        ('ph|search/shemale', 'Pornhub·人妖'),
        ('ph|search/cosplay', 'Pornhub·Cosplay'),
        ('ph|search/stockings', 'Pornhub·丝袜'),
        ('ph|search/masturbation', 'Pornhub·自慰'),
        ('porntrex|categories/japanese', 'Porntrex·日本'),
        ('porntrex|categories/russian', 'Porntrex·俄罗斯'),
        ('porntrex|categories/lesbian', 'Porntrex·女同'),
        ('porntrex|categories/indian', 'Porntrex·印度'),
        ('porntrex|categories/blonde', 'Porntrex·金发'),
        ('porntrex|categories/milf', 'Porntrex·熟女'),
        ('porntrex|categories/amateur', 'Porntrex·素人'),
        ('porntrex|categories/uniform', 'Porntrex·制服'),
        ('porntrex|categories/petite', 'Porntrex·娇小'),
        ('porntrex|categories/skinny', 'Porntrex·瘦'),
        ('porntrex|categories/solo', 'Porntrex·单人'),
        ('porntrex|categories/masturbation', 'Porntrex·自慰'),
        ('porntrex|categories/creampie', 'Porntrex·中出'),
        ('porntrex|categories/czech', 'Porntrex·捷克'),
        ('teenxy|latinas', 'TEENXY·🌎拉丁'),
        ('teenxy|czech-porn', 'TEENXY·🇨🇿捷克'),
        ('teenxy|search/vietnamese', 'TEENXY·🇻🇳越南搜索'),
        ('teenxy|search/filipina', 'TEENXY·🇵🇭菲律宾搜索'),
        ('teenxy|search/sri%20lankan', 'TEENXY·🇱🇰斯里兰卡搜索'),
        ('teenxy|search/kazakh', 'TEENXY·🇰🇿哈萨克斯坦搜索'),
        ('teenxy|search/ukrainian', 'TEENXY·🇺🇦乌克兰搜索'),
        ('teenxy|search/belarusian', 'TEENXY·🇧🇾白俄罗斯搜索'),
        ('teenxy|search/slovak', 'TEENXY·🇸🇰斯洛伐克搜索'),
        ('teenxy|search/hungarian', 'TEENXY·🇭🇺匈牙利搜索'),
        ('teenxy|search/romanian', 'TEENXY·🇷🇴罗马尼亚搜索'),
        ('teenxy|search/turkish', 'TEENXY·🇹🇷土耳其搜索'),
        ('teenxy|search/french', 'TEENXY·🇫🇷法国搜索'),
        ('teenxy|search/german', 'TEENXY·🇩🇪德国搜索'),
        ('teenxy|search/italian', 'TEENXY·🇮🇹意大利搜索'),
        ('teenxy|search/spanish', 'TEENXY·🇪🇸西班牙搜索'),
        ('teenxy|search/dutch', 'TEENXY·🇳🇱荷兰搜索'),
        ('teenxy|search/swedish', 'TEENXY·🇸🇪瑞典搜索'),
        ('teenxy|search/danish', 'TEENXY·🇩🇰丹麦搜索'),
        ('teenxy|search/irish', 'TEENXY·🇮🇪爱尔兰搜索'),
        ('teenxy|search/canadian', 'TEENXY·🇨🇦加拿大搜索'),
        ('teenxy|search/mexican', 'TEENXY·🇲🇽墨西哥搜索'),
        ('teenxy|search/argentina', 'TEENXY·🇦🇷阿根廷搜索'),
        ('teenxy|search/colombian', 'TEENXY·🇨🇴哥伦比亚搜索'),
        ('teenxy|search/venezuelan', 'TEENXY·🇻🇪委内瑞拉搜索'),
        ('teenxy|search/cuban', 'TEENXY·🇨🇺古巴搜索'),
        ('teenxy|search/puerto%20rican', 'TEENXY·🇵🇷波多黎各搜索'),
        ('teenxy|search/australian', 'TEENXY·🇦🇺澳大利亚搜索'),
        ('teenxy|search/south%20african', 'TEENXY·🇿🇦南非搜索'),
        ('teenxy|search/afghan', 'TEENXY·🇦🇫阿富汗搜索'),
        ('teenxy|search/arab', 'TEENXY·🌙阿拉伯搜索'),
        ('teenxy|search/african', 'TEENXY·🌍非洲搜索'),
        ('teenxy|search/european', 'TEENXY·🇪🇺欧洲搜索'),
        ('teenxy|search/chinese%20beautiful', 'TEENXY·🇨🇳中国精选搜索'),
        ('teenxy|search/japanese%20beautiful', 'TEENXY·🇯🇵日本精选搜索'),
        ('teenxy|search/thai%20beautiful', 'TEENXY·🇹🇭泰国精选搜索'),
        ('teenxy|search/russian%20beautiful', 'TEENXY·🇷🇺俄罗斯精选搜索'),
        ('teenxy|search/ukrainian%20beautiful', 'TEENXY·🇺🇦乌克兰精选搜索'),
        ('teenxy|search/czech%20beautiful', 'TEENXY·🇨🇿捷克精选搜索'),
        ('teenxy|search/british%20beautiful', 'TEENXY·🇬🇧英国精选搜索'),
        ('teenxy|search/french%20beautiful', 'TEENXY·🇫🇷法国精选搜索'),
        ('teenxy|search/italian%20beautiful', 'TEENXY·🇮🇹意大利精选搜索'),
        ('teenxy|search/latina%20beautiful', 'TEENXY·🌎拉丁精选搜索'),
        ('teenxy|search/european%20beautiful', 'TEENXY·🇪🇺欧洲精选搜索'),
        ('teenxy|search/chinese', 'TEENXY·🇨🇳中国搜索'),
        ('teenxy|search/thai', 'TEENXY·🇹🇭泰国搜索'),
        ('teenxy|search/korean', 'TEENXY·🇰🇷韩国搜索'),
        ('teenxy|search/latina', 'TEENXY·🌎拉丁搜索'),
        ('teenxy|search/ebony', 'TEENXY·黑人搜索'),
        ('teenxy|search/pregnant', 'TEENXY·孕妇搜索'),
        ('teenxy|search/onlyfans', 'TEENXY·OnlyFans搜索'),
        ('teenxy|search/webcam', 'TEENXY·主播搜索'),
        ('teenxy|search/maid', 'TEENXY·女仆搜索'),
        ('teenxy|search/nurse', 'TEENXY·护士搜索'),
        ('teenxy|search/bikini', 'TEENXY·比基尼搜索'),
        ('teenxy|search/yoga', 'TEENXY·瑜伽搜索'),
        ('teenxy|search/massage', 'TEENXY·按摩搜索'),
        ('xv|pregnant', 'XVideos·孕妇搜索'),
        ('xv|maid', 'XVideos·女仆搜索'),
        ('xv|bikini', 'XVideos·比基尼搜索'),
        ('xv|yoga', 'XVideos·瑜伽搜索'),
        ('xv|voyeur', 'XVideos·偷窥搜索'),
        ('xv|massage', 'XVideos·按摩搜索'),
        ('xv|lingerie', 'XVideos·内衣搜索'),
        ('xv|casting', 'XVideos·试镜搜索'),
        ('xv|webcam', 'XVideos·主播搜索'),
        ('xv|glasses', 'XVideos·眼镜搜索'),
        ('xv|hairy', 'XVideos·多毛搜索'),
        ('xv|big clit', 'XVideos·大阴蒂搜索'),
        ('youporn|model/angela-white', 'YouPorn·模特·Angela White'),
        ('youporn|channel/brazzers', 'YouPorn·频道·Brazzers'),
        ('redtube|model/angela+white', 'RedTube·模特·Angela White'),
        ('tube8|model/angela-white', 'Tube8·模特·Angela White'),
        ('thumbzilla|model/angela-white', 'Thumbzilla·模特·Angela White'),
        ('thumbzilla|channel/puba', 'Thumbzilla·频道·Puba'),
        ('pornzog|model/angela-white', 'PornZog·模特·Angela White'),
        ('rule34|model/jackerman', 'Rule34Video·模特·Jackerman'),
        ('elitebabes|metart', 'EliteBabes·MetArt视频搜索'),  # Lissa Key站内5条全图集播不了,换MetArt视频(实测60条可播)
        ('teenxy|models/sweetie-fox', 'TEENXY·模特·Sweetie Fox'),
        ('porntrex|models/angela-white', 'Porntrex·模特·Angela White'),
        ('porntrex|channels/faphouse', 'Porntrex·频道·FapHouse'),
        ('ph|channel/brazzers', 'Pornhub·频道·Brazzers'),
        ('sunporno|model/angela-white', 'SunPorno·模特·Angela White'),
        ('teenxy|models/eva-elfie', 'TEENXY·模特·Eva Elfie'),
        ('youporn|model/eva-elfie', 'YouPorn·模特·Eva Elfie'),
        ('redtube|model/eva+elfie', 'RedTube·模特·Eva Elfie'),
        ('pornzog|model/eva-elfie', 'PornZog·模特·Eva Elfie'),
        ('eporner|eva elfie', 'Eporner·Eva Elfie搜索'),
    ]
    CATS = _sort_cats(CATS)
    BLOCK_WORDS = ("teen", "school", "college", "18 year", "18-year", "young girl", "little girl")
    CN_TIDS = {"xv|chinese webcam", "xv|tanhua chinese", "xv|chinese couple",
               "xv|chinese pink", "xv|91CM"}
    KEEP_CN = re.compile(
        r"chinese|china|mainland|domestic|jelly media|model\s?media|maitreya|中文|国产|探花|糖心|天美|蜜桃|网红|主播|华人|国模|91\s?cm|tangxin|tianmei|mitao|tanhua|madou|麻豆|beijing|shanghai|guangzhou|shenzhen|\bMD-\d|\bMDCM\b|\bGDCM\b|\bMLCM\b|[一-鿿]",
        re.I)
    DROP_NONCN = re.compile(
        r"japanese|japan|korean|korea|thai\b|thailand|vietnamese|vietnam|indian|india|taiwan|hong\s?kong|filipina|indonesian|malaysian|latina|colombia|brazilian|russian|ukrainian|american|british|french|german|italian|spanish|arab|turkish|ebony|african|mexican|czech|polish|romanian|[぀-ヿ가-힯฀-๿]",
        re.I)
    XV_COUNTRY_FILTER = {
        "korean girl": r"korean|korea|[가-힯]",
        "japanese": r"japanese|japan|jav|[぀-ヿ]",
        "thai": r"thai|thailand|[฀-๿]",
        "vietnamese": r"vietnamese|vietnam",
        "indian girl": r"indian|india|hindi|desi",
        "taiwanese girl": r"taiwan|台湾|台灣",
        "hong kong girl": r"hong\s?kong|香港",
    }
    TEENXY_COUNTRY_FILTER = {
        "teenxy|search/chinese%20beautiful": r"chinese|china",
        "teenxy|search/japanese%20beautiful": r"japanese|japan",
        "teenxy|search/thai%20beautiful": r"thai|thailand",
        "teenxy|search/russian%20beautiful": r"russian|russia",
        "teenxy|search/ukrainian%20beautiful": r"ukrainian|ukraine",
        "teenxy|search/czech%20beautiful": r"czech",
        "teenxy|search/british%20beautiful": r"british|britain",
        "teenxy|search/french%20beautiful": r"french|france",
        "teenxy|search/italian%20beautiful": r"italian|italy",
        "teenxy|search/latina%20beautiful": r"latina|latino",
        "teenxy|search/european%20beautiful": r"european|europe",
        "teenxy|search/chinese": r"chinese|china",
        "teenxy|search/thai": r"thai|thailand",
        "teenxy|search/korean": r"korean|korea",
        "teenxy|search/vietnamese": r"vietnamese|vietnam",
        "teenxy|search/filipina": r"filipina|filipino|philippines",
        "teenxy|search/sri%20lankan": r"sri\s?lankan|sri\s?lanka",
        "teenxy|search/kazakh": r"kazakh",
        "teenxy|search/ukrainian": r"ukrainian|ukraine",
        "teenxy|search/belarusian": r"belarusian|belarus",
        "teenxy|search/slovak": r"slovak",
        "teenxy|search/hungarian": r"hungarian|hungary",
        "teenxy|search/romanian": r"romanian|romania",
        "teenxy|search/turkish": r"turkish|turkey|\bturk\b",
        "teenxy|search/french": r"french|france",
        "teenxy|search/german": r"german|germany",
        "teenxy|search/italian": r"italian|italy",
        "teenxy|search/spanish": r"spanish|spain",
        "teenxy|search/dutch": r"dutch|netherlands|holland|amsterdam",
        "teenxy|search/swedish": r"swedish|sweden",
        "teenxy|search/danish": r"danish|denmark",
        "teenxy|search/irish": r"irish|ireland",
        "teenxy|search/canadian": r"canadian|canada",
        "teenxy|search/mexican": r"mexican|mexico",
        "teenxy|search/argentina": r"argentina|argentinian",
        "teenxy|search/colombian": r"colombian|colombia",
        "teenxy|search/venezuelan": r"venezuelan|venezuela",
        "teenxy|search/cuban": r"cuban|cuba",
        "teenxy|search/puerto%20rican": r"puerto\s?rican|puerto\s?rico",
        "teenxy|search/australian": r"australian|australia",
        "teenxy|search/south%20african": r"south[\s-]african|south\s?africa",
        "teenxy|search/afghan": r"afghan",
        "teenxy|search/arab": r"arab|muslim",
        "teenxy|search/african": r"african|africa",
        "teenxy|search/european": r"european|europe",
    }
    TEENXY_MERGE = {
        "teenxy|search/chinese%20beautiful": ["chinese beautiful", "chinese babe", "chinese girl", "chinese cutie"],
        "teenxy|search/japanese%20beautiful": ["japanese beautiful", "japanese babe", "japanese beauty"],
        "teenxy|search/thai%20beautiful": ["thai beautiful", "thai babe", "thai beauty"],
        "teenxy|search/russian%20beautiful": ["russian beautiful", "russian babe", "russian beauty"],
        "teenxy|search/ukrainian%20beautiful": ["ukrainian beautiful", "ukrainian babe", "ukrainian beauty", "ukrainian girl"],
        "teenxy|search/czech%20beautiful": ["czech beautiful", "czech babe", "czech beauty"],
        "teenxy|search/british%20beautiful": ["british beautiful", "british babe", "british beauty"],
        "teenxy|search/french%20beautiful": ["french beautiful", "french babe", "french beauty"],
        "teenxy|search/italian%20beautiful": ["italian beautiful", "italian babe", "italian beauty"],
        "teenxy|search/latina%20beautiful": ["latina beautiful", "latina babe", "latina beauty"],
        "teenxy|search/european%20beautiful": ["european beautiful", "european babe", "european beauty"],
        "teenxy|search/vietnamese": ["vietnamese", "vietnam"],
        "teenxy|search/filipina": ["filipina", "philippines", "filipina babe"],
        "teenxy|search/sri%20lankan": ["sri lankan", "sri lankan girl", "sri lankan babe"],
        "teenxy|search/kazakh": ["kazakh", "kazakh girl", "kazakh babe"],
        "teenxy|search/belarusian": ["belarusian", "belarusian girl", "belarusian babe"],
        "teenxy|search/slovak": ["slovak", "slovak girl", "slovak babe"],
        "teenxy|search/turkish": ["turkish", "turk", "turkish girl"],
        "teenxy|search/danish": ["danish", "danish girl", "danish babe"],
        "teenxy|search/afghan": ["afghan", "afghan girl", "afghan babe"],
        "teenxy|search/australian": ["australian", "australia", "australian babe"],
        "teenxy|search/swedish": ["swedish", "swedish babe", "swedish girl"],
        "teenxy|search/irish": ["irish", "irish babe", "irish girl"],
        "teenxy|search/cuban": ["cuban", "cuban babe", "cuban girl"],
        "teenxy|search/dutch": ["dutch", "amsterdam", "dutch girl"],
        "teenxy|search/venezuelan": ["venezuelan", "venezuelan babe", "venezuelan girl"],
        "teenxy|search/puerto%20rican": ["puerto rican", "puerto rican babe", "puerto rican girl"],
        "teenxy|search/south%20african": ["south african", "south african babe", "south african girl"],
        "teenxy|search/mexican": ["mexican", "mexico", "mexican babe"],
        "teenxy|search/colombian": ["colombian", "colombia", "colombian babe"],
        "teenxy|search/arab": ["arab", "arabic", "muslim", "arab babe"],
        "teenxy|search/african": ["african", "africa", "african babe"],
        "teenxy|search/european": ["european", "europe", "european babe"],
        "teenxy|search/hungarian": ["hungarian", "hungarian babe", "hungarian girl"],
        "teenxy|search/romanian": ["romanian", "romanian babe", "romanian girl"],
        "teenxy|search/canadian": ["canadian", "canadian babe", "canadian girl"],
        "teenxy|search/argentina": ["argentina", "argentina babe", "argentinian"],
        "teenxy|search/korean": ["korean", "korean babe", "korean girl", "korea"],
    }
    SC_MIRRORS = ["https://xlivesex.com", "https://zh.xlivesex.com", "https://zh.stripchats.io",
                  "https://stripchats.io", "https://zh.stripol.com", "https://stripchat.global",
                  "https://stripchat.cam", "https://stripchat.com"]
    SC_KEY_MAP = {
        "Zokee2OhPh9kugh4": "Quean4cai9boJa5a", "Zeechoej4aleeshi": "ubahjae7goPoodi6",
        "Ook7quaiNgiyuhai": "EQueeGh2kaewa3ch", "Fq6m2TO2ZeBkRPm9": "xb6di1NF9EFXHUwb",
        "GrRncsoByZmsiT6L": "NigHYyOD9l4rvAEb", "1Dzcc6OjP73LKbtI": "Y64UVwX5RrIWnOLp",
        "N2oLovTIXb0o28Uj": "ABE7Sj8jh3oPM2ae", "NTK9aqcLmNFMWrpQ": "tOcYOap4Ty1l9Jzb",
        "7uUnbD0jMCB9GH32": "lzCQ6QBTnLpB0zMF", "Ohi7eTRBpkAuML0l": "kExe29N2sLFrHGqu",
        "OLzu7QlySkG2fVRn": "CsovScFH9VirSJ4Z",
    }
    _sess = None
    _cache = {}
    def getName(self):
        return "鲍鱼tv4.0"
    def init(self, extend=""):
        if getattr(Spider, "_warmed", False):
            return
        Spider._warmed = True
        def _warm():
            try:
                self._session(); self._groups(); self._home_list(); self._prefetch_top()
            except Exception:
                pass
        try:
            import threading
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
    def _session(self, new=False):
        import requests
        if new:
            sess = requests.Session()
            try:
                from requests.adapters import HTTPAdapter
                sess.mount("https://", HTTPAdapter(pool_connections=64, pool_maxsize=64, max_retries=0))
                sess.mount("http://", HTTPAdapter(pool_connections=64, pool_maxsize=64, max_retries=0))
            except Exception:
                pass
            return sess
        if Spider._sess is None:
            Spider._sess = self._session(new=True)
        return Spider._sess
    def _cache_put(self, key, val):
        Spider._cache[key] = (time.time(), val)
        if len(Spider._cache) > 520:  # tv140:插入序淘汰不排序,滚动中put不再O(n log n)卡帧
            for k in list(Spider._cache)[:120]:
                Spider._cache.pop(k, None)
    def _cached(self, key, ttl, fn):
        hit = Spider._cache.get(key)
        if hit and time.time() - hit[0] < ttl:
            return hit[1]
        val = fn()
        if val:
            self._cache_put(key, val)
        return val
    _pic_cache = {}
    _PRESET_B64 = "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"  # tv154:预置首屏真数据(2026-12-27抓取,28分组各8条+首页10条),打开秒出后台刷新更新
    _preset_cache = None
    _preset_refreshed = {}
    def _preset(self):
        if Spider._preset_cache is None:
            try:
                import zlib as _z
                Spider._preset_cache = json.loads(_z.decompress(base64.b64decode(Spider._PRESET_B64)).decode())
            except Exception:
                Spider._preset_cache = {}
        return Spider._preset_cache
    def _preset_items(self, items):
        vids = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2], "vod_remarks": i[3]} for i in (items or [])]
        return self._shrink_list(vids, prio=0, wait=0.25)
    def _preset_refresh(self, key, tid):
        import threading as _t
        now = time.time()
        if now - Spider._preset_refreshed.get(key, 0) < 120:
            return
        Spider._preset_refreshed[key] = now
        def run():
            try:
                _r = self._cat_upstream(tid, 1, force=True)
                _lst = (_r or {}).get("list") or []
                if _lst:
                    self._shrink_list(_lst[:16], prio=1)
            except Exception:
                pass
        try:
            _t.Thread(target=run, daemon=True).start()
        except Exception:
            pass
    _title_cache = {}
    _groups_cache = None
    _prefetch_at = 0
    _prefetch_cancel = False
    _shrink_cache = {}
    def _shrink_pic(self, url):
        _hit = Spider._shrink_cache.get(url or "")
        if _hit is not None:
            return _hit
        _raw = Spider._shrink_pic_once(url)
        _out = _raw
        # tv151:海报全走本地代理+并行预取。150分流直连后中间后面站海报慢:壳子串行加载
        # 直连CDN一张张等;代理这边16路并行先抓进缓存,壳子串行拿本地秒出。原图字节不变画质不动。
        if "type=img" in _raw:  # tv152:爱交加密海报登记原图,纳入并行预取解密
            try:
                from urllib.parse import parse_qs as _pq, urlparse as _up
                _u = base64.b64decode(_pq(_up(_raw).query).get("url", [""])[0]).decode()
                if len(Spider._pic_raw) > 4000:
                    for _k in list(Spider._pic_raw)[:500]:
                        Spider._pic_raw.pop(_k, None)
                Spider._pic_raw[_raw] = "img:" + _u
            except Exception:
                pass
        if _raw.startswith("http") and "127.0.0.1" not in _raw \
                and "type=img" not in _raw and "type=pic" not in _raw:  # tv153:全站海报走代理并行预取,壳子拿缓存秒出
            _proxy = self._proxy_base()
            _sep = "&" if "?" in _proxy else "?"
            _out = "%s%surl=%s&type=pic" % (_proxy, _sep, quote(base64.b64encode(_raw.encode()).decode()))
            if len(Spider._pic_raw) > 4000:
                for _k in list(Spider._pic_raw)[:500]:
                    Spider._pic_raw.pop(_k, None)
            Spider._pic_raw[_out] = _raw
        if len(Spider._shrink_cache) > 4000:
            for _k in list(Spider._shrink_cache)[:500]:
                Spider._shrink_cache.pop(_k, None)
        Spider._shrink_cache[url or ""] = _out
        return _out
    _pic_raw = {}
    _pic_bytes = {}
    _pic_inflight = {}
    _pic_sem = None
    def _pic_referer(self, url):
        _map = (("pix-cdn77.", None), ("tn.txxx.tube", "https://txxx.com/"),
                ("tn.upornia.com", "https://upornia.com/"), ("tn.hdzog.com", "https://hdzog.com/"),
                ("hctn.nv7s.com", "https://hclips.com/"), ("pornzog.com", "https://pornzog.com/"),
                ("teenxy.com", "https://teenxy.com/"), ("elitebabes.com", "https://www.elitebabes.com/"),
                ("externulls.com", "https://beeg.com/"), ("aijiaox", "https://aijiaox.com/"),
                ("xvideos-cdn", "https://www.xvideos.com/"), ("xnxx-cdn", "https://www.xnxx.com/"),
                ("phncdn", "https://www.pornhub.com/"), ("xhcdn", "https://xhamster.com/"),
                ("porntrex", "https://www.porntrex.com/"), ("eporner", "https://www.eporner.com/"),
                ("pornone", "https://pornone.com/"), ("empflix", "https://www.empflix.com/"),
                ("sunporno", "https://www.sunporno.com/"), ("rule34", "https://rule34video.com/"),
                ("mmcdn", "https://chaturbate.com/"), ("doppiocdn", "https://stripchat.com/"),
                ("ypncdn", "https://www.youporn.com/"), ("rdtcdn", "https://www.redtube.com/"),
                ("t8cdn", "https://www.tube8.com/"), ("phncdn", "https://www.pornhub.com/"),
                ("cdntrex", "https://www.porntrex.com/"), ("nv7s.com", "https://hclips.com/"),
                ("pornzog", "https://pornzog.com/"), ("eporner", "https://www.eporner.com/"),
                ("pornone", "https://pornone.com/"), ("empflix", "https://www.empflix.com/"),
                ("sunporno", "https://www.sunporno.com/"), ("teenxy", "https://teenxy.com/"),
                ("elitebabes", "https://www.elitebabes.com/"), ("externulls", "https://beeg.com/"),
                ("xhcdn", "https://xhamster.com/"), ("xvideos-cdn", "https://www.xvideos.com/"),
                ("xnxx-cdn", "https://www.xnxx.com/"), ("strpst", "https://stripchat.com/"),
                ("rule34video", "https://rule34video.com/"))
        for _h, _r in _map:
            if _h in url:
                if _r:
                    return _r
                return ("https://www.pornhub.com/" if "phncdn" in url else
                        "https://www.redtube.com/" if "rdtcdn" in url else
                        "https://www.tube8.com/" if "t8cdn" in url else
                        "https://www.youporn.com/")
        return None
    _pic_queue = None
    _pic_queued = {}
    _pic_seq = 0
    _pic_workers_on = False
    _bg_pause_until = 0
    def _pic_dispatcher(self):
        # tv152:单调度器8路,优先级 当前页0>下页1>后台预热2;同图去重,已排队可升优先级,
        # 新当前页进来时未开跑的旧下页/后台任务让路(旧版各预取各开线程池+信号量无序抢,
        # 当前页海报排在下页/后台后面,排满>28直接丢弃预取,下滑就冷串行等)。
        import threading, heapq
        if Spider._pic_queue is None:
            Spider._pic_queue = []
            Spider._pic_cond = threading.Condition()
        if not Spider._pic_workers_on:
            Spider._pic_workers_on = True
            for _i in range(24):  # tv154:24路,当前页独占带宽
                threading.Thread(target=self._pic_worker, daemon=True).start()
        return Spider._pic_cond
    _pic_running = {0: 0, 1: 0, 2: 0}
    def _pic_worker(self):
        # tv152:后台预热最多2路、下页最多6路同时跑,当前页永远有空通道插队;
        # 不限流时后台224张预热占满8路,当前页反而排队更慢(实测Elite/Stripchat中招)。
        cond = Spider._pic_cond
        caps = {0: 24, 1: 6, 2: 1}  # tv154:当前页24路独占,下页6,后台只1路不抢真机带宽
        while True:
            with cond:
                job = None; prio = 0
                while job is None:
                    if not Spider._pic_queue:
                        cond.wait(); continue
                    for idx, q in enumerate(Spider._pic_queue):
                        if Spider._pic_running[q[0]] < caps[q[0]]:
                            prio, _seq, job = Spider._pic_queue.pop(idx)
                            break
                    if job is None:
                        cond.wait(0.2)
                Spider._pic_queued.pop(job, None)
                Spider._pic_running[prio] += 1
            try:
                if job.startswith("img:"):
                    self._img_fetch(job[4:])
                else:
                    self._pic_fetch_now(job)
            except Exception:
                pass
            finally:
                with cond:
                    Spider._pic_running[prio] -= 1
                    cond.notify_all()
    def _pic_enqueue(self, jobs, prio=0):
        import heapq
        cond = self._pic_dispatcher()
        with cond:
            if prio == 0:  # 当前页优先:未开跑的低优先任务先撤,带宽全给当前页
                Spider._pic_queue = [q for q in Spider._pic_queue if q[0] == 0]
                Spider._pic_queued = {q[2]: q[0] for q in Spider._pic_queue}
                heapq.heapify(Spider._pic_queue)
            for job in dict.fromkeys(jobs):
                if not job:
                    continue
                if job.startswith("img:"):
                    if job[4:] in getattr(Spider, "_img_cache", {}):
                        continue
                elif job in Spider._pic_bytes:
                    continue
                old = Spider._pic_queued.get(job)
                if old is not None and old <= prio:
                    continue
                if old is not None:  # 升优先级:旧条目作废重排
                    Spider._pic_queue = [q for q in Spider._pic_queue if q[2] != job]
                    heapq.heapify(Spider._pic_queue)
                Spider._pic_seq += 1
                heapq.heappush(Spider._pic_queue, (prio, Spider._pic_seq, job))
                Spider._pic_queued[job] = prio
            cond.notify_all()
    def _pic_wait(self, jobs, budget):
        # tv152:当前页海报并行抓,齐了(或预算到)再出列表,壳子拿到全是缓存秒出;
        # 旧版列表先出,壳子串行请求首图要等预取1-2.7秒,后面才陆续出。
        deadline = time.time() + budget
        want = [j for j in dict.fromkeys(jobs) if j]
        while time.time() < deadline:
            done = 0
            for j in want:
                if j.startswith("img:"):
                    if j[4:] in getattr(Spider, "_img_cache", {}):
                        done += 1
                elif j in Spider._pic_bytes:
                    done += 1
            if done >= len(want):
                break
            if done >= max(1, (len(want) + 1) // 2) and time.time() > deadline - budget + 0.35:
                break  # tv153:够一半就出列表壳子先显示,慢图后台继续抓请求时加入在飞不重抓
            time.sleep(0.03)
    def _pic_fetch_now(self, url):
        import threading
        _hit = Spider._pic_bytes.get(url)
        if _hit:
            return _hit
        _ev = Spider._pic_inflight.get(url)
        if _ev is not None:
            _ev.wait(2.5)
            return Spider._pic_bytes.get(url) or [502, "text/plain", "pic timeout"]
        _ev = threading.Event()
        Spider._pic_inflight[url] = _ev
        try:
            _hdrs = {"User-Agent": self.UA, "Accept": "image/webp,image/jpeg,image/*,*/*"}
            _ref = self._pic_referer(url)
            if _ref:
                _hdrs["Referer"] = _ref
            _out = [502, "text/plain", "pic fail"]
            for _try in range(2):
                try:
                    _r = self._session().get(url, headers=_hdrs,
                                             timeout=(1.2, 3.0) if _try == 0 else (1.0, 2.0))  # tv154:真机超时太紧失败重试更慢,放宽单次抓齐
                    _ct = _r.headers.get("content-type") or ""
                    if _r.status_code == 200 and _ct.startswith("image/") and len(_r.content) > 500:
                        _out = [200, _ct.split(";")[0], _r.content]
                        break
                    if _r.status_code in (403, 404, 410):
                        break  # tv152:403/404重试只会再等一遍,立刻放弃不拖串行队列
                except Exception:
                    pass
            if _out[0] == 200:
                if len(Spider._pic_bytes) > 1500:
                    for _k in list(Spider._pic_bytes)[:300]:
                        Spider._pic_bytes.pop(_k, None)
                Spider._pic_bytes[url] = _out
            return _out
        finally:
            Spider._pic_inflight.pop(url, None)
            _ev.set()
    def _img_fetch(self, url):
        # tv152:爱交加密海报统一抓取+解密+在飞合并,预取和壳子请求共用一份
        import threading
        cache = getattr(Spider, "_img_cache", None)
        if cache is None:
            cache = Spider._img_cache = {}
        if url in cache:
            return cache[url]
        _ev = Spider._pic_inflight.get("img:" + url)
        if _ev is not None:
            _ev.wait(4)
            return cache.get(url) or [502, "text/plain", "img timeout"]
        _ev = threading.Event()
        Spider._pic_inflight["img:" + url] = _ev
        try:
            plain = b""
            for _try in range(2):
                try:
                    r = self._session().get(url, headers={"User-Agent": self.UA,
                                               "Referer": "https://aijiaox.com/"},
                                 timeout=(1.5, 3) if _try == 0 else (1, 2))
                    if r.status_code in (403, 404, 410):
                        break
                    plain = self._aes_cbc_decrypt(r.content)
                    if plain[:2] == b"\xff\xd8" or plain[:4] == b"RIFF":
                        break
                except Exception:
                    plain = b""
            if plain[:2] == b"\xff\xd8":
                out = [200, "image/jpeg", plain]
            elif plain[:4] == b"RIFF":
                out = [200, "image/webp", plain]
            else:
                return [502, "text/plain", "img decrypt fail"]
            if len(cache) > 200:
                for k in list(cache)[:80]:
                    cache.pop(k, None)
            cache[url] = out
            return out
        finally:
            Spider._pic_inflight.pop("img:" + url, None)
            _ev.set()
    def _pic_fetch(self, url):
        # 壳子串行请求入口:没缓存就插队到最高优先级等结果,不排在后台预热后面
        if url in Spider._pic_bytes:
            return Spider._pic_bytes[url]
        self._pic_enqueue([url], prio=0)
        self._pic_wait([url], 3.0)
        return Spider._pic_bytes.get(url) or self._pic_fetch_now(url)
    def _pic_prefetch(self, raws, prio=1):
        self._pic_enqueue(list(raws or []), prio=prio)
    @staticmethod
    def _shrink_pic_once(url):
        u = (url or "").strip()
        if u.startswith("//"):
            u = "https:" + u
        if "pornone.com" in u:
            return re.sub(r"/b(\d+\.jpg)(\?|$)", r"/d\1\2", u)
        if "@Referer=" in u:
            u = u.split("@Referer=")[0]
        if "externulls.com" in u:  # Beeg海报480x270实测16KB，400档放大一档不糊
            return re.sub(r"size=\d+x\d+", "size=480x270", u)
        if "empflix" in u:
            return re.sub(r"q\d+w\d+r", "q80w560r", u)  # tv142:EmpFlix调回560宽高清档
        if "eporner.com" in u and re.search(r"_\d+\.(jpg|webp)$", u):
            return re.sub(r"_\d+\.(jpg|webp)$", "_240.jpg", u)  # 427x240 jpg实测200；_240.webp多站404黑屏已修
        if "thumb.live.mmcdn.com/ri/" in u:
            return u.replace("/ri/", "/riw/")  # CB直播480x270实测7KB，360档太小放大
        if "-thumb-small" in u:
            return u.replace("-thumb-small", "-thumb-big")  # SC直播400x300
        if "teenxy.com" in u and u.endswith("_1.webp"):
            return u[:-5] + ".jpg"  # TEENXY 300x170源图上限，jpg版10KB比webp5KB锐利不糊(老板截图反馈)
        if "elitebabes.com" in u and "_masonry_" in u:
            return re.sub(r"_masonry_\d+", "_masonry_600", u)  # tv142:Elite调回600x338高清档
        m = re.match(r"(https?://([^/]+)/contents/videos_screenshots/\d+/\d+)/preview\.jpg", u)
        if m:
            _sz = {"porntrex": "300x168", "txxx": "288x162", "upornia": "360x240",
                   "hclips": "240x180", "hdzog": "300x169", "sunporno": "320x180",
                   "rule34": "336x189"}
            _dim = next((v for k, v in _sz.items() if k in m.group(2)), "320x180")
            return m.group(1) + "/" + _dim + "/1.jpg"
        return u
    def _shrink_list(self, vids, prio=0, wait=0):
        out = []
        for v in vids or []:
            pic = self._shrink_pic(v.get("vod_pic") or "")
            if v.get("vod_id") and pic:
                Spider._pic_cache[v["vod_id"]] = pic  # 详情页复用已加载小图，点开秒出
            if v.get("vod_id") and v.get("vod_name"):
                Spider._title_cache[v["vod_id"]] = v["vod_name"][:80]  # 详情秒开不用抓页取标题
            out.append({
                "vod_id": v.get("vod_id", ""),
                "vod_name": (v.get("vod_name") or "")[:30],  # tv141:标题短一点布局轻
                "vod_pic": pic,
                "vod_remarks": (v.get("vod_remarks") or "")[:12],
            })
        if len(Spider._pic_cache) > 600:
            for k in list(Spider._pic_cache)[:200]:
                Spider._pic_cache.pop(k, None)
        if len(Spider._title_cache) > 600:
            for k in list(Spider._title_cache)[:200]:
                Spider._title_cache.pop(k, None)
        _jobs = [Spider._pic_raw.get(v["vod_pic"], "") for v in out]
        self._pic_prefetch(_jobs, prio=prio)  # tv152:优先级调度预取
        if wait:
            self._pic_wait(_jobs, wait)
        return out
    def _clean(self, s):
        return html_lib.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()
    def _fetch_full(self, url, referer=None, ua=None, timeout=4, headers=None,
                    data=None, new_session=False):
        """返回 (text, final_url, status)。状态码不丢弃 body（EliteBabes翻页404带正文）。"""
        h = {"User-Agent": ua or self.UA,
             "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
             "Accept": "text/html,application/xhtml+xml,application/json,*/*;q=0.8",
             "Accept-Encoding": "gzip, deflate"}
        if referer:
            h["Referer"] = referer
        if headers:
            h.update(headers)
        try:
            sess = self._session(new=new_session)
            if data is not None:
                r = sess.post(url, headers=h, data=data, timeout=(2, timeout))
            else:
                r = sess.get(url, headers=h, timeout=(2, timeout))
            return r.text or "", r.url or url, r.status_code
        except Exception:
            return "", url, 0
    def _fetch(self, url, referer=None, ua=None, timeout=4, headers=None, data=None,
               marker=None, minlen=0, tries=1):
        """抓页；marker/minlen 不满足视为年龄墙/空壳，换新session重试。"""
        _nocache = data is not None or ".m3u8" in url or "roomlist" in url or "get_edge" in url or "doppiocdn" in url
        _fk = "fetch|" + url
        _hit = None if _nocache else Spider._cache.get(_fk)
        if _hit and time.time() - _hit[0] < 600 and _hit[1] \
                and (not marker or marker in _hit[1]) and len(_hit[1]) >= minlen:
            return _hit[1]
        text = ""
        for i in range(max(1, tries)):
            text, _final, _st = self._fetch_full(
                url, referer=referer, ua=ua, timeout=timeout, headers=headers,
                data=data, new_session=(i > 0))
            if text and (not marker or marker in text) and len(text) >= minlen:
                _small_html = len(text) < 30000 and text.lstrip()[:15].lower().startswith(("<!doctype", "<html"))
                if not _nocache and len(text) > 2000 and not _small_html and (not marker or marker in text):
                    self._cache_put(_fk, text)  # 年龄墙/挑战小页不缓存，防毒死播放20分钟
                return text
        return text
    def _fetch_race(self, url, referer=None, marker=None, minlen=0, ua=None, n=3, timeout=4):
        """并行竞速抓页：年龄墙随机版约1/3，串行重试慢；3路先出真页者胜。"""
        _fk = "fetch|" + url
        _hit = Spider._cache.get(_fk)
        if _hit and time.time() - _hit[0] < 600 and _hit[1] and (not marker or marker in _hit[1]) and len(_hit[1]) >= minlen:
            return _hit[1]
        best = [""]
        _race_t0 = time.time()
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=n)
            futs = [ex.submit(self._fetch_full, url, referer, ua, timeout, None, None, i > 0)
                    for i in range(n)]
            try:
                for f in as_completed(futs, timeout=timeout + 1):
                    try:
                        text = f.result()[0] or ""
                    except Exception:
                        text = ""
                    if len(text) > len(best[0]):
                        best[0] = text
                    if text and (not marker or marker in text) and len(text) >= minlen:
                        if "bl:40" in text:
                            continue  # MG模糊海报版，等等其他路的清晰版
                        ex.shutdown(wait=False, cancel_futures=True)
                        if len(text) > 2000:
                            self._cache_put(_fk, text)
                        return text
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        if best[0] and (not marker or marker in best[0]):
            return best[0]
        return self._fetch(url, referer, ua=ua, timeout=min(timeout, 1.5), marker=marker, minlen=minlen, tries=1) or best[0]
    def _fetch_text(self, url, referer=None):
        return self._fetch(url, referer or (self.HOST + "/"))
    _ASIAN_K = ("亚洲", "中国", "韩国", "日本", "泰国", "越南", "台湾", "香港", "菲律宾",
                "印尼", "马来西亚", "探花", "糖心", "天美", "蜜桃", "91制片厂", "麻豆",
                "饼干姐姐", "玩偶姐姐", "传媒", "按摩店")
    _BEAUTY_K = ("WOWGIRLS", "MetArt", "SexArt", "Hegre", "Femjoy", "Playboy", "Vixen",
                 "X-Art", "Joymii", "高画质", "美女", "精选", "女神", "粉", "馒头",
                 "大长腿", "身材", "白虎", "特写")
    def _groups(self):
        if Spider._groups_cache is not None:
            return Spider._groups_cache
        asian = [(t, n) for t, n in self.CATS if t != "nikia|recommend"
                 and "综艺" not in n and any(k in n for k in self._ASIAN_K)]
        beauty = [(t, n) for t, n in self.CATS if (t, n) not in asian
                  and t != "nikia|recommend" and "综艺" not in n
                  and any(k in n for k in self._BEAUTY_K)]
        sites, order = {}, []
        for t, n in self.CATS:
            pre = t.split("|")[0]
            if pre == "nikia":
                continue
            if pre not in sites:
                sites[pre] = []
                order.append(pre)
            sites[pre].append((t, n))
        def prio(c):
            t, n = c
            site_q = {"teenxy": 0, "elitebabes": 1, "beeg": 2, "porntrex": 3,
                      "xv": 4, "ph": 5, "xnxx": 6}.get(t.split("|")[0], 9)
            kw = 0 if any(k in n for k in ("WOWGIRLS", "MetArt", "SexArt", "Hegre",
                                           "Femjoy", "Playboy", "Vixen", "X-Art",
                                           "Joymii", "高画质", "粉", "馒头")) else \
                1 if any(k in n for k in ("美女", "精选", "女神", "身材", "大长腿",
                                          "白虎", "特写")) else 2
            return (kw, site_q)
        asian.sort(key=prio)
        beauty.sort(key=prio)
        _site_rank = {"aijiao": -1, "teenxy": 0, "elitebabes": 1, "beeg": 2, "porntrex": 3,
                      "xv": 4, "ph": 5, "xnxx": 6, "youporn": 7, "xhamster": 8,
                      "txxx": 9, "hclips": 10, "upornia": 11, "hdzog": 12,
                      "pornzog": 13, "redtube": 14, "tube8": 15, "thumbzilla": 16,
                      "eporner": 17, "pornone": 18, "empflix": 19, "sunporno": 20,
                      "rule34": 21, "cb": 22, "sc": 23}
        _asian_order = ['XVideos·亚洲大长腿', 'XVideos·亚洲特写搜索', 'XVideos·亚洲主播女神搜索', 'TEENXY·亚洲', 'TEENXY·日本', 'TEENXY·中国搜索', 'TEENXY·泰国搜索', 'TEENXY·韩国搜索', 'EliteBabes·亚洲搜索', 'EliteBabes·韩国搜索', 'EliteBabes·中国搜索', 'Beeg·亚洲', 'Beeg·日本', 'Beeg·韩国', 'Beeg·中国', 'Beeg·泰国', 'Porntrex·亚洲', 'Porntrex·日本', 'XVideos·中国网红搜索', 'XVideos·探花搜索', 'XVideos·糖心搜索', 'XVideos·天美免费搜索', 'XVideos·蜜桃搜索', 'XVideos·91制片厂搜索', 'XVideos·韩国', 'XVideos·日本', 'XVideos·泰国', 'XVideos·越南', 'XVideos·菲律宾', 'XVideos·印尼', 'XVideos·马来西亚', 'XVideos·台湾', 'XVideos·香港', 'XVideos·亚洲', 'Pornhub·亚洲', 'Pornhub·日本', 'Pornhub·韩国', 'Pornhub·中国', 'Pornhub·泰国', 'XNXX·亚洲', 'XNXX·日本', 'XNXX·韩国', 'XNXX·中国', 'XNXX·泰国', 'YouPorn·亚洲', 'RedTube·亚洲', 'Tube8·亚洲', 'Eporner·亚洲', 'PornOne·亚洲', 'xHamster·亚洲', 'TXXX·亚洲', 'SunPorno·亚洲', 'PornZog·亚洲', 'Rule34Video·亚洲', 'HClips·亚洲', 'Upornia·亚洲', 'HDZog·亚洲', 'YouPorn·日本', 'YouPorn·韩国', 'RedTube·日本', 'RedTube·韩国', 'Tube8·日本', 'Tube8·韩国', 'Eporner·日本', 'Eporner·韩国', 'PornOne·日本', 'PornOne·韩国', 'xHamster·日本', 'xHamster·韩国', 'TXXX·日本', 'TXXX·韩国', 'PornZog·日本', 'PornZog·韩国', 'Rule34Video·日本', 'Rule34Video·韩国', 'HClips·日本', 'HClips·韩国', 'Upornia·日本', 'Upornia·韩国', 'HDZog·日本', 'HDZog·韩国', 'Thumbzilla·亚洲', 'Thumbzilla·日本', 'Thumbzilla·韩国', 'SunPorno·日本', 'SunPorno·韩国', 'EmpFlix·亚洲', 'EmpFlix·日本', 'EmpFlix·韩国', 'Chaturbate·直播·亚洲', 'Chaturbate·直播·亚洲女', 'Chaturbate·直播·中国', 'Stripchat·直播·中国', 'Stripchat·直播·亚洲', 'YouPorn·泰国', 'RedTube·中国', 'RedTube·泰国', 'Tube8·中国', 'Tube8·泰国', 'Thumbzilla·中国', 'Thumbzilla·泰国', 'Eporner·中国', 'Eporner·泰国', 'Eporner·菲律宾', 'PornOne·中国', 'PornOne·泰国', 'xHamster·中国', 'SunPorno·中国', 'SunPorno·泰国', 'EmpFlix·中国', 'EmpFlix·泰国', 'PornZog·中国', 'PornZog·泰国', 'TXXX·中国', 'TXXX·泰国', 'HClips·中国', 'HClips·泰国', 'Upornia·中国', 'Upornia·泰国', 'HDZog·中国', 'HDZog·泰国']
        def _norm_name(n):
            return re.sub(r'[\U0001F1E6-\U0001F1FF]{2}|🌏|🌎|🌍|🌙', '', n)
        _ao = {_n: _i for _i, _n in enumerate(_asian_order)}
        asian.sort(key=lambda c: (_ao.get(_norm_name(c[1]), 1000),
                                  _site_rank.get(c[0].split("|")[0], 99), c[1]))
        beauty.sort(key=lambda c: (_site_rank.get(c[0].split("|")[0], 99), c[1]))
        def _type_rank(c):
            _t, n = c
            if any(k in n for k in ("最新", "热门", "全部", "精选", "推荐")):
                return 0
            if any(k in n for k in self._ASIAN_K):
                return 1
            if "模特" in n or "频道" in n or "直播" in n:
                return 3
            if n.endswith("搜索"):
                return 4
            return 2
        import re as _re
        _flag = _re.compile(r'[\U0001F1E6-\U0001F1FF]{2}|🌏|🌎|🌍|🌙')
        _major = ["teenxy|russian-porno", "teenxy|search/russian%20beautiful",
                  "teenxy|search/ukrainian", "teenxy|search/ukrainian%20beautiful",
                  "teenxy|czech-porn", "teenxy|search/czech%20beautiful",
                  "teenxy|japanese-porn", "teenxy|search/chinese%20beautiful",
                  "teenxy|search/korean", "teenxy|search/thai%20beautiful",
                  "teenxy|american-porn", "teenxy|british-porn"]
        _cat_order = {t: i for i, (t, _n) in enumerate(self.CATS)}
        def _teenxy_rank(c):
            if c[0] == "teenxy|asian-porn":
                return (0, 0)
            if _flag.search(c[1]):
                return (1, _major.index(c[0]) if c[0] in _major else 100 + _cat_order.get(c[0], 999))
            return (2, _type_rank(c) * 10000 + _cat_order.get(c[0], 999))
        for _pre in sites:
            if _pre == "teenxy":
                sites[_pre].sort(key=_teenxy_rank)
            elif _pre == "aijiao":
                sites[_pre].sort(key=lambda c: _cat_order.get(c[0], 999))  # 麻豆传媒排筛选最前
            else:
                sites[_pre].sort(key=lambda c: (_type_rank(c), c[1]))
        site_order = ["aijiao", "teenxy", "elitebabes", "beeg", "porntrex", "xv", "ph",
                      "xnxx", "youporn", "xhamster", "txxx", "hclips", "upornia",
                      "hdzog", "pornzog", "redtube", "tube8", "thumbzilla",
                      "eporner", "pornone", "empflix", "sunporno", "rule34",
                      "cb", "sc"]
        order.sort(key=lambda pre: site_order.index(pre) if pre in site_order else 99)
        groups = [("nikia|recommend", "Nikia·推荐", None),
                  ("group|site:teenxy", sites["teenxy"][0][1].split("·")[0], sites["teenxy"]),
                  ("group|asian", "亚洲·分类", asian),
                  ("group|beauty", "颜值高·粉嫩身材好", beauty),
                  ("group|site:aijiao", sites["aijiao"][0][1].split("·")[0], sites["aijiao"])]
        for pre in order:
            if pre in ("teenxy", "aijiao"):
                continue
            label = sites[pre][0][1].split("·")[0]
            groups.append(("group|site:" + pre, label, sites[pre]))
        Spider._groups_cache = groups
        return groups
    _home_payload = None
    def homeContent(self, filter):
        if Spider._home_payload is not None:
            classes, filters = Spider._home_payload
            lst = self.homeVideoContent().get("list") or []
            return {"class": classes, "filters": filters, "list": lst}
        classes, filters = [], {}
        for gid, gname, cats in self._groups():
            classes.append({"type_id": gid, "type_name": gname})
            if cats:
                def _label(n, gid=gid, gname=gname):
                    if gid.startswith("group|site:") and n.startswith(gname + "·"):
                        return n[len(gname) + 1:]
                    return n
                filters[gid] = [{"key": "cat", "name": "分类",
                                 "value": [{"n": _label(n), "v": str(i)} for i, (t, n) in enumerate(cats)]}]
        Spider._home_payload = (classes, filters)  # tv148:866筛选只建一次,打开不重算
        lst = self.homeVideoContent().get("list") or []
        return {"class": classes, "filters": filters, "list": lst}
    _bg_warm_on = False
    def _prefetch_top(self):
        # tv152:后台3路低优先预热所有顶层站列表+需代理海报;进站暂停6秒,当前页永远优先。
        if Spider._bg_warm_on:
            return
        Spider._bg_warm_on = True
        def run():
            try:
                import threading as _t
                _t.Event().wait(0.5)  # tv154:前排分组大图启动即预热
                tids = []
                for gid, _gname, cats in self._groups():
                    tid = cats[0][0] if cats else gid
                    if tid not in tids:
                        tids.append(tid)
                _slow = ("hclips|", "sunporno|", "eporner|", "porntrex|", "ph|")
                _front = tids[:4]  # tv154:Nikia/TEENXY/亚洲/颜值高大图最先预热,打开不黑屏
                tids = _front + sorted([x for x in tids[4:]],
                                       key=lambda x: (2 if x.startswith("cb|") else
                                                      0 if x.startswith(_slow) else 1))
                def _warm_chunk(_tids):
                    for tid in _tids:
                        while time.time() < getattr(Spider, "_bg_pause_until", 0):
                            _t.Event().wait(0.5)
                        try:
                            hit = Spider._cache.get("cat|%s|1" % tid)
                            if not hit or time.time() - hit[0] >= 1000:
                                r = self._cat_upstream(tid, 1)
                            else:
                                r = hit[1]
                            lst = (r or {}).get("list") or []
                            if lst:
                                _jobs = [Spider._pic_raw.get(v.get("vod_pic", ""), "")
                                         for v in self._shrink_list(lst[:8], prio=2)]
                                self._pic_wait(_jobs, 5)
                        except Exception:
                            pass
                        _t.Event().wait(0.15)
                _ths = [_t.Thread(target=_warm_chunk, args=(tids[i::3],), daemon=True)
                        for i in range(3)]
                for t in _ths:
                    t.start()
                for t in _ths:
                    t.join()
            except Exception:
                pass
            finally:
                Spider._bg_warm_on = False
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            Spider._bg_warm_on = False
    def homeVideoContent(self):
        _items = (self._preset().get("home") or [])
        if _items:
            try:
                import threading as _t
                _t.Thread(target=lambda: self._home_list(), daemon=True).start()
            except Exception:
                pass
            self._prefetch_top()
            return {"list": self._preset_items(_items)}
        return {"list": self._home_list()}
    def _home_list(self):
        def build():
            jobs = [
                lambda: [v for v in self._parse_teenxy(
                    self._fetch_text(self.HOST + "/search/Nikia/"))
                    if "nikia" in (v.get("vod_name") or "").lower()],
                lambda: [v for v in self._parse_xv(self._fetch(
                    "https://www.xvideos.com/?k=Nikia+WOWGIRLS&p=0",
                    "https://www.xvideos.com/"), "https://www.xvideos.com", "XVideos")
                    if "nikia" in (v.get("vod_name") or "").lower()],
                lambda: self._parse_teenxy(self._fetch_text(self.HOST + "/new/")),
                lambda: self._parse_teenxy(self._fetch_text(self.HOST + "/asian-porn/")),
                lambda: self._tube_list("elitebabes", 1, key="asian"),  # 亚洲位走快站，不等XV慢路
                lambda: self._beeg_list(1, "asian"),
            ]
            out, seen, seen_pic = [], set(), set()
            try:
                from concurrent.futures import ThreadPoolExecutor, as_completed
                ex = ThreadPoolExecutor(max_workers=6)
                fut_map = {ex.submit(j): i for i, j in enumerate(jobs)}
                parts = [[] for _ in jobs]
                try:
                    for f in as_completed(fut_map, timeout=0.85):  # tv148  # tv145:货够早出,封顶不变防首页空
                        try:
                            parts[fut_map[f]] = f.result() or []
                        except Exception:
                            pass
                        if sum(len(x) for x in parts) >= 16 and (parts[0] or parts[1]):  # tv148:货够10条早出
                            break  # Nikia+轮转货够10条,慢站不等了海报先出
                except Exception:
                    pass
                if sum(len(x) for x in parts) < 16:  # tv150:货不够才多等,货够0.85秒早出
                    try:
                        for f in as_completed([f for f in fut_map if not f.done()], timeout=1.4):
                            try:
                                parts[fut_map[f]] = f.result() or []
                            except Exception:
                                pass
                            if sum(len(x) for x in parts) >= 16:
                                break
                    except Exception:
                        pass
                ex.shutdown(wait=False, cancel_futures=True)
            except Exception:
                parts = []
            if parts:
                nikia = sorted(parts[0] + parts[1], key=lambda v: (
                    1 if "preview_360p" in (v.get("vod_pic") or "") else 0,
                    0 if "wowgirls" in (v.get("vod_name") or "").lower() else 1))
                for v in nikia:
                    if len(out) >= 4 or "preview_360p" in (v.get("vod_pic") or ""):
                        continue  # 首页避89KB大海报先黑后出，分类里资源一条不少
                    if v.get("vod_id") not in seen and v.get("vod_pic") \
                            and v["vod_pic"] not in seen_pic:
                        seen.add(v["vod_id"]); seen_pic.add(v["vod_pic"]); out.append(v)
                parts = parts[2:]
            for _allow_big in (False, True):
                idx = 0
                while len(out) < 10 and any(idx < len(p) for p in parts):  # tv141:首页10条
                    for part in parts:
                        if idx < len(part):
                            v = part[idx]
                            if (v.get("vod_id") not in seen and v.get("vod_pic")
                                    and v["vod_pic"] not in seen_pic
                                    and (_allow_big or "preview_360p" not in v["vod_pic"])):
                                seen.add(v["vod_id"])
                                seen_pic.add(v["vod_pic"])
                                out.append(v)
                                if len(out) >= 10:
                                    break
                    idx += 1
                if len(out) >= 10:
                    break
            def _pw(v):
                pic = v.get("vod_pic") or ""
                return (3 if "preview_360p" in pic else
                        2 if "xvideos-cdn" in pic or "xnxx-cdn" in pic else
                        1 if "pix-cdn77" in pic else 0)
            if len(out) < 6:  # tv150:兜底只用已缓存分类,不再 fresh抓一遍拖首页
                for _k in ("cat|teenxy|asian-porn|1", "cat|teenxy|new|1"):
                    _h = Spider._cache.get(_k)
                    if _h and _h[1].get("list"):
                        for v in _h[1]["list"]:
                            if v.get("vod_id") not in seen and v.get("vod_pic"):
                                seen.add(v["vod_id"]); out.append(v)
                            if len(out) >= 10:
                                break
                    if len(out) >= 10:
                        break
            return out[:4] + sorted(out[4:10], key=_pw)  # 首页海报优先：小图快图靠前首屏秒出
        hit = Spider._cache.get("home")
        if not (hit and hit[1]):
            _ev = getattr(Spider, "_home_building", None)
            if _ev is not None:  # tv148:init预热中,等它不重复6路抓首页抢带宽
                _ev.wait(1.0)
                hit = Spider._cache.get("home")
        if hit and hit[1]:
            if time.time() - hit[0] >= 600:
                try:
                    import threading
                    def _rb():
                        try:
                            v = build()
                            if v:
                                self._cache_put("home", v)
                        except Exception:
                            pass
                    threading.Thread(target=_rb, daemon=True).start()
                except Exception:
                    pass
            return self._shrink_list(hit[1], prio=0, wait=0.9)
        import threading as _th
        _ev = _th.Event(); Spider._home_building = _ev
        try:
            val = build()
        finally:
            Spider._home_building = None; _ev.set()
        if val:
            self._cache_put("home", val)
        return self._shrink_list(val, prio=0, wait=0.9)
    def _resolve_tid(self, tid, extend):
        if not (tid or "").startswith("group|"):
            return tid
        cats = None
        for gid, _gname, gcats in self._groups():
            if gid == tid:
                cats = gcats
                break
        if not cats:
            return "teenxy|asian-porn"
        want = ""
        if isinstance(extend, dict):
            want = extend.get("cat") or ""
        elif isinstance(extend, str) and extend:
            try:
                want = json.loads(extend).get("cat") or ""
            except Exception:
                want = extend
        if str(want).isdigit() and int(want) < len(cats):
            return cats[int(want)][0]
        valid = {t for t, _n in cats}
        return want if want in valid else cats[0][0]
    _inflight = {}
    _group_pick = {}
    _pool_locks = {}
    def _cat_upstream(self, tid, upstream, force=False):
        live = (tid or "").split("|")[0] in ("cb", "sc")
        ttl = 90 if live else 1200
        key = "cat|%s|%s" % (tid, upstream)
        hit = Spider._cache.get(key)
        now = time.time()
        if hit and now - hit[0] < ttl and (hit[1].get("list") or not force):
            return hit[1]  # tv151:force时空缓存不认,上游空页能当场重试破年龄墙/限流
        if hit and now - hit[0] < ttl + 1800 and hit[1].get("list"):
            self._bg_refresh(key, tid, upstream)  # 过期先返，后台刷新
            return hit[1]
        _ev = Spider._inflight.get(key)
        if _ev is not None:  # tv145:同分类后台预取中,等它出结果不重复抓一遍
            _ev.wait(3.5)
            hit = Spider._cache.get(key)
            if hit and hit[1].get("list"):
                return hit[1]
        import threading as _th
        _ev = _th.Event(); Spider._inflight[key] = _ev
        t0 = time.time()
        try:
            r = self._category_once(tid, upstream)
        finally:
            Spider._inflight.pop(key, None); _ev.set()
        if not r.get("list") and not live and time.time() - t0 < 1.2:  # tv145:直播空不重试叠等
            r = self._category_once(tid, upstream)  # 快空才重试(限流假空)；慢空不叠加等待
        if r.get("list"):
            self._cache_put(key, r)
        else:
            Spider._cache[key] = (now - ttl + 8, r)  # tv148:负缓存只8秒,空分类很快能重抓不锁死
        return r
    def categoryContent(self, tid, pg, filter, extend):
        Spider._bg_pause_until = time.time() + 20  # tv154:进站后台预热暂停20秒,真机带宽全给当前页海报,之后1路续跑
        if (tid or "").startswith("group|"):
            want = ""
            if isinstance(extend, dict):
                want = str(extend.get("cat") or "")
            elif isinstance(extend, str) and extend:
                try:
                    want = str(json.loads(extend).get("cat") or "")
                except Exception:
                    want = extend
            if want in ("", "0"):
                cats = []
                for gid, _n, gcats in self._groups():
                    if gid == tid:
                        cats = gcats or []
                        break
                # tv151:分组默认定死一个分类翻页。旧版3分类竞速3.5秒封顶,中间后面站
                # 上游补页>3.5秒就返回无页码空页,壳子下滑卡死在加载中;且每页竞速赢家
                # 不同会串分类重复。现在首选分类等它出货(预取/池缓存命中时秒出),
                # 真空了才顺序换下一个分类兜底,记住赢家后续页跟它走。
                _try = cats[:2] if tid in ("group|site:cb", "group|site:sc") else cats[:4]
                if tid == "group|asian":  # 默认出快站TEENXY亚洲，筛选顺序照图不动
                    _try = [c for c in cats if c[0] == "teenxy|asian-porn"] + _try
                _pick = Spider._group_pick.get(tid)
                if _pick:
                    _try = [c for c in _try if c[0] == _pick] + [c for c in _try if c[0] != _pick]
                try:
                    _page = max(1, int(pg))
                except Exception:
                    _page = 1
                _deadline = time.time() + (14 if _page > 1 else 12)
                if _page == 1:
                    _pitems = ((self._preset().get("groups") or {}).get(tid) or [])
                    if _pitems:
                        _rtid = _pitems[0][4] if len(_pitems[0]) > 4 else (cats[0][0] if cats else tid)
                        Spider._group_pick[tid] = _rtid
                        self._preset_refresh(tid, _rtid)
                        return {"list": self._preset_items(_pitems), "page": 1,
                                "pagecount": 999, "limit": 8, "total": 999999}
                for _ct, _cn in _try:
                    if time.time() > _deadline:
                        break
                    try:
                        r = self._category_page(_ct, pg, filter, {})
                    except Exception:
                        r = {"list": []}
                    if r.get("list"):
                        Spider._group_pick[tid] = _ct
                        return r
                return {"list": [], "page": _page,
                        "pagecount": max(1, _page - 1) if _page > 1 else 1,
                        "limit": 8, "total": 0}
        try:
            if int(pg) == 1:
                for _gid, _items in (self._preset().get("groups") or {}).items():
                    if _items and len(_items[0]) > 4 and _items[0][4] == tid:
                        self._preset_refresh(_gid, tid)
                        return {"list": self._preset_items(_items), "page": 1,
                                "pagecount": 999, "limit": 8, "total": 999999}
        except Exception:
            pass
        return self._category_page(tid, pg, filter, extend)
    def _category_page(self, tid, pg, filter, extend):
        # tv151:同分类翻页串行锁,壳子连滑并发请求不再串池/重复/丢页
        import threading as _th
        _tid = self._resolve_tid(tid, extend)
        _lock = Spider._pool_locks.get(_tid)
        if _lock is None:
            _lock = Spider._pool_locks[_tid] = _th.Lock()
        with _lock:
            return self._category_page_locked(_tid, pg, filter, extend)
    def _category_page_locked(self, tid, pg, filter, extend):
        tid = self._resolve_tid(tid, extend)
        try:
            page = max(1, int(pg))
        except Exception:
            page = 1
        PAGE = 8  # tv141:每页8张海报,解码/加载突发-20%滑动跟手,资源翻页一条不少
        start = (page - 1) * PAGE
        _live = tid.startswith(("cb|", "sc|"))
        _pc = getattr(Spider, "_pool_cache", None)
        if _pc is None:
            _pc = Spider._pool_cache = {}
        _st = None if _live else _pc.get(tid)
        if _st and _st[1] and time.time() - _st[0] < 600:  # tv148:空池子不认,防空分类锁600秒
            pool, seen, upstream, exhausted = _st[1], _st[2], _st[3], _st[4]
        else:
            pool, seen, upstream, exhausted = [], set(), 1, False
        def _short(v):  # 14秒预览/短上传剔除(Rule34真短片站/直播保留)
            if tid.startswith(("rule34|", "cb|", "sc|")):
                return False
            mm = re.search(r"(\d+):(\d{2})(?::(\d{2}))?\s*$", v.get("vod_remarks") or "")
            if not mm:
                return False
            sec = int(mm.group(1)) * 3600 + int(mm.group(2)) * 60 + int(mm.group(3)) if mm.group(3) else int(mm.group(1)) * 60 + int(mm.group(2))
            return sec <= 35
        _t_start = time.time()
        _empty_streak = 0
        _did_force = False
        while not exhausted and len(pool) <= start + PAGE and upstream <= 80:
            r = self._cat_upstream(tid, upstream)
            lst = r.get("list") or []
            if not lst and not _did_force and time.time() - _t_start < 5 \
                    and (not r.get("_end") or (not pool and page == 1)):
                _did_force = True
                # tv151:上游空页多半年龄墙/限流假空,当场强制重试一次,不再标结束锁死下滑
                r = self._cat_upstream(tid, upstream, force=True)
                lst = r.get("list") or []
            _added = 0
            for v in lst:
                if v.get("vod_id") not in seen and not _short(v):
                    seen.add(v.get("vod_id"))
                    pool.append(v)
                    _added += 1
            pc = r.get("pagecount") or 999
            upstream += 1
            if r.get("_end") or (lst and pc < 999 and upstream - 1 >= pc):
                exhausted = True
                break
            if not lst:
                _empty_streak += 1
                if _empty_streak >= 3:
                    break  # 连空3上游页先返现有货,不标exhausted下次下滑还能再补
            elif _added == 0:
                _empty_streak += 1
                if _empty_streak >= 4:
                    break  # 全重复/全短片连4页,防一页请求连抓几十秒卡死
            else:
                _empty_streak = 0
            if len(pool) > start + PAGE:
                break
            if time.time() - _t_start > 9 and len(pool) > start:
                break  # tv151:9秒预算,本页已有货就先出,不让下滑无限转圈
        if not _live and pool:  # tv148:空池子永不缓存
            if len(_pc) > 60:
                for _k in list(_pc)[:20]:
                    _pc.pop(_k, None)
            _pc[tid] = [time.time(), pool, seen, upstream, exhausted]
        pool = list(pool)  # 副本做大海报后置,不污染缓存池顺序
        if any("preview_360p" in (v.get("vod_pic") or "") for v in pool):
            kept, deferred, big = [], [], 0
            for v in pool:
                if "preview_360p" in (v.get("vod_pic") or ""):
                    if big >= 1 and len(kept) % PAGE < PAGE - 1:  # 每页最多1张89KB大海报，其余后置不丢
                        deferred.append(v)
                        continue
                    big += 1
                    if len(kept) % PAGE == PAGE - 1:
                        big = 0
                kept.append(v)
            pool = kept + deferred
        sub = self._shrink_list(pool[start:start + PAGE], prio=0, wait=0.65)  # tv154:列表最多等0.65秒出,不再骨架屏1-2秒;海报最高优先在飞壳子加入不重抓
        if len(pool) > start + PAGE:
            self._shrink_list(pool[start + PAGE:start + PAGE * 3], prio=1)  # tv154:下两页海报一并预取,下滑不黑屏
        if not exhausted and len(pool) - (start + PAGE) < PAGE * 6:  # tv152:剩<6页就备下上游,下滑不撞补页等待
            # tv151:池子剩不到4页就提前抓下上游页,滑到补页点时货已在缓存
            self._bg_refresh("cat|%s|%s" % (tid, upstream), tid, upstream)
        pagecount = max(1, (len(pool) + PAGE - 1) // PAGE) if exhausted else 999
        if page == 1:
            self._preparse_first(sub)
        return {"list": sub, "page": page, "pagecount": pagecount,
                "limit": PAGE, "total": len(pool) if exhausted else (999999 if pool else 0)}
    _preparsed = set()
    def _preparse_first(self, vids):
        targets = []
        for v in (vids or [])[:4]:  # tv153:预解析前4条,点哪条都快起播
            vid = v.get("vod_id") or ""
            if vid and vid not in Spider._preparsed and not vid.startswith(("cb|", "sc|")):
                Spider._preparsed.add(vid)
                targets.append(vid)
        if not targets:
            return
        if len(Spider._preparsed) > 300:
            Spider._preparsed = set(list(Spider._preparsed)[-100:])
        def run():
            try:
                import threading as _t
                _t.Event().wait(1.0)  # tv153:海报已并行预取,预解析1秒后跑点播命中缓存秒起
                for vid in targets:
                    self.detailContent([vid])
                    _t.Event().wait(0.15)  # tv148:间隔缩短,不抢播放带宽
            except Exception:
                pass
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            pass
    def _bg_refresh(self, key, tid, upstream):
        if getattr(Spider, "_refreshing", None) is None:
            Spider._refreshing = set()
        if key in Spider._refreshing or len(Spider._refreshing) >= 4:  # tv151:下页预取4路
            return
        Spider._refreshing.add(key)
        def run():
            try:
                import threading as _t
                pass  # tv152:立刻预取下上游页,不等0.2秒
                r = self._category_once(tid, upstream)
                if r.get("list"):
                    self._cache_put(key, r)
                    self._shrink_list(r["list"][:16], prio=1)  # tv152:下批两页海报一并预热
            except Exception:
                pass
            finally:
                Spider._refreshing.discard(key)
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            Spider._refreshing.discard(key)
    MADOU_TIDS = {"xv|麻豆", "xnxx|madou", "txxx|麻豆", "upornia|麻豆",
                  "hdzog|麻豆", "eporner|madou"}
    KEEP_MADOU = re.compile(
        r"madou|model\s?media|麻豆|\bMD[-WP]|\bMDCM\b|\bMDX[- ]|\bMDSR\b|\bMKY[- ]|\bMDHT\b|\bMAD[- ]\d|\bBLX[- ]\d",
        re.I)
    BRAND_KEEP = {
        "xv|Jelly Media": re.compile(r"jelly\s?media|天美", re.I),
        "xnxx|Jelly Media": re.compile(r"jelly\s?media|天美", re.I),
        "eporner|糖心": re.compile(r"糖心", re.I),
        "eporner|玩偶姐姐": re.compile(r"玩偶姐姐|hong\s?kong\s?doll", re.I),
    }
    def _apply_filters(self, tid, site, path, vids):
        if tid in self.MADOU_TIDS or tid in self.BRAND_KEEP:
            _keep = self.KEEP_MADOU if tid in self.MADOU_TIDS else self.BRAND_KEEP[tid]
            def _dur_ok(v):
                r = v.get("vod_remarks") or ""
                mm = re.search(r"(\d+)\s*min", r)
                if mm:
                    return int(mm.group(1)) >= 4
                mm = re.search(r"(\d+):(\d{2})(?::(\d{2}))?\s*$", r)
                if mm:
                    sec = int(mm.group(1)) * 3600 + int(mm.group(2)) * 60 + int(mm.group(3)) \
                        if mm.group(3) else int(mm.group(1)) * 60 + int(mm.group(2))
                    return sec >= 240
                return True
            return [v for v in vids if _keep.search(v["vod_name"])
                    and "trailer" not in v["vod_name"].lower()
                    and "预告" not in v["vod_name"] and _dur_ok(v)]
        if tid in self.CN_TIDS:
            kept = [v for v in vids if self.KEEP_CN.search(v["vod_name"])
                    and not self.DROP_NONCN.search(v["vod_name"])]
            return kept if len(kept) >= 5 else vids
        if tid in self.TEENXY_COUNTRY_FILTER:
            pat = re.compile(self.TEENXY_COUNTRY_FILTER[tid], re.I)
            return [v for v in vids if pat.search(v["vod_name"])]
        if site == "xv" and path in self.XV_COUNTRY_FILTER:
            pat = re.compile(self.XV_COUNTRY_FILTER[path], re.I)
            kept = [v for v in vids if pat.search(v["vod_name"])]
            return kept if len(kept) >= 8 else vids
        if "masturbation" in tid or tid == "teenxy|fingering":
            pat = re.compile(r"masturbat|fingering|dildo|vibrator|clit|solo|joi|"
                             r"rub(bing)? (her|my|pussy|clit)|touch(ing)? (her|my)self|"
                             r"pussy play|手淫|自慰|扣逼", re.I)
            drop = re.compile(r"\bfuck|\bcock\b|sex with|blowjob|\bbj\b", re.I)
            strong = re.compile(r"masturbat|fingering|手淫|自慰|扣逼", re.I)
            return [v for v in vids if pat.search(v["vod_name"])
                    and (strong.search(v["vod_name"]) or not drop.search(v["vod_name"]))]
        if tid == "xv|black stockings":
            return [v for v in vids if "blacked" not in v["vod_name"].lower()]
        return vids
    def _aijiao_list(self, page, path):
        if (path or "").startswith("tag:"):
            base = "https://aijiaox.com/tag/%s/" % quote(path[4:])
        else:
            base = "https://aijiaox.com/category/%s/" % quote(path or "madouchuanmei")
        url = base if page <= 1 else base + "%d/" % page
        text = self._fetch_race(url, "https://aijiaox.com/", marker="VideoObject", minlen=5000, n=2, timeout=5)
        pics = re.findall(r'[xz]-image-loader-url="(https://[^"]+)"', text or "") or \
            re.findall(r'data-fallback-src="(https://pic\.[^"]+)"', text or "")
        out = []
        for i, (name, wurl, pic, dh, dm, ds) in enumerate(re.findall(
                r'"@type":\s*"VideoObject".*?"name":\s*"([^"]+)".*?"url":\s*"(https://aijiaox\.com/watch/[^"]+)".*?"thumbnailUrl":\s*"([^"]+)".*?"duration":\s*"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?"',
                text or "", re.S)):
            sec = int(dh or 0) * 3600 + int(dm or 0) * 60 + int(ds or 0)
            raw_pic = (pics[i] if i < len(pics) else pic).replace("&amp;", "&")
            out.append({"vod_id": wurl, "vod_name": self._clean(name),
                        "vod_pic": self._aijiao_pic(raw_pic),
                        "vod_remarks": "爱交 %d:%02d" % (sec // 60, sec % 60) if sec else "爱交"})
        return out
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
            proxy += ("&" if "?" in proxy else "?") + "siteKey=baoyu"
        return proxy
    def _aijiao_pic(self, url):
        proxy = self._proxy_base()
        sep = "&" if "?" in proxy else "?"
        return "%s%surl=%s&type=img" % (
            proxy, sep, quote(base64.b64encode(url.encode()).decode()))
    _aes_tables = None
    @staticmethod
    def _aes_cbc_decrypt(data, key=b"f5d965df75336270", iv=b"97b60394abc2fbe1"):
        try:  # 壳子带pycryptodome时走C加速，纯Python逐块解密在手机上慢
            from Crypto.Cipher import AES
            return AES.new(key, AES.MODE_CBC, iv).decrypt(data[:len(data) // 16 * 16])
        except Exception:
            pass
        sbox = list(bytes.fromhex(
            "637c777bf26b6fc53001672bfed7ab76ca82c97dfa5947f0add4a2af9ca472c0"
            "b7fd9326363ff7cc34a5e5f171d8311504c723c31896059a071280e2eb27b275"
            "09832c1a1b6e5aa0523bd6b329e32f8453d100ed20fcb15b6acbbe394a4c58cf"
            "d0efaafb434d338545f9027f503c9fa851a3408f929d38f5bcb6da2110fff3d2"
            "cd0c13ec5f974417c4a77e3d645d197360814fdc222a908846eeb814de5e0bdb"
            "e0323a0a4906245cc2d3ac629195e479e7c8376d8dd54ea96c56f4ea657aae08"
            "ba78252e1ca6b4c6e8dd741f4bbd8b8a703eb5664803f60e613557b986c11d9e"
            "e1f8981169d98e949b1e87e9ce5528df8ca1890dbfe6426841992d0fb054bb16"))
        inv = [0] * 256
        for i, v in enumerate(sbox):
            inv[v] = i
        w = list(key)
        rcon = 1
        while len(w) < 176:
            t = w[-4:]
            if len(w) % 16 == 0:
                t = [sbox[t[1]] ^ rcon, sbox[t[2]], sbox[t[3]], sbox[t[0]]]
                rcon = ((rcon << 1) ^ (0x1B if rcon & 0x80 else 0)) & 0xFF
            for b in t:
                w.append(w[-16] ^ b)
        def _mul_table(b):
            tab = []
            for a in range(256):
                r, x, y = 0, a, b
                while y:
                    if y & 1:
                        r ^= x
                    x = ((x << 1) ^ (0x1B if x & 0x80 else 0)) & 0xFF
                    y >>= 1
                tab.append(r)
            return tab
        m9, m11, m13, m14 = (_mul_table(b) for b in (9, 11, 13, 14))
        out = bytearray()
        prev = list(iv)
        for off in range(0, len(data) - 15, 16):
            st = list(data[off:off + 16])
            for rnd in range(10, 0, -1):
                rk = w[rnd * 16:rnd * 16 + 16]
                st = [st[i] ^ rk[i] for i in range(16)]
                if rnd < 10:  # inv mix columns
                    for c in range(4):
                        a0, a1, a2, a3 = st[c * 4:c * 4 + 4]
                        st[c * 4:c * 4 + 4] = [
                            m14[a0] ^ m11[a1] ^ m13[a2] ^ m9[a3],
                            m9[a0] ^ m14[a1] ^ m11[a2] ^ m13[a3],
                            m13[a0] ^ m9[a1] ^ m14[a2] ^ m11[a3],
                            m11[a0] ^ m13[a1] ^ m9[a2] ^ m14[a3]]
                st = [st[((i // 4 - i % 4) % 4) * 4 + i % 4] for i in range(16)]  # inv shift rows
                st = [inv[b] for b in st]
            st = [st[i] ^ w[i] ^ prev[i] for i in range(16)]
            out += bytes(st)
            prev = list(data[off:off + 16])
        return bytes(out)
    def _aijiao_play(self, page):
        slug = page.rstrip("/").split("/")[-1]
        text = self._fetch("https://aijiaox.com/embed/%s/" % slug,
                           "https://aijiaox.com/", timeout=8, minlen=500)
        mm = re.search(r'data-video_id="(\d+)"', text or "")
        if not mm:
            text = self._fetch(page, "https://aijiaox.com/", timeout=8, minlen=5000)
            mm = re.search(r'data-video_id="(\d+)"', text or "")
        if not mm:
            return ""
        def _post():
            sess = self._session(new=True)
            r = sess.post("https://aijiaox.com/videos/%s/playback" % mm.group(1),
                          headers={"User-Agent": self.UA, "Referer": page,
                                   "Content-Type": "application/json",
                                   "Accept": "application/json",
                                   "Origin": "https://aijiaox.com"},
                          data="{}", timeout=(3, 10))
            data = (r.json() or {}).get("data") or {}
            return (data.get("streams") or {}).get("main") or ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_post) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=11):
                    try:
                        url = f.result()
                    except Exception:
                        url = ""
                    if url:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return url
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        return ""
    def _category_once(self, tid, page):
        tid = tid or "teenxy|search/Nikia"
        site, _, path = tid.partition("|")
        vids = []
        _end = False  # tv151:真没货才True;抓空/年龄墙False,池子会重试跳页不锁死下滑
        try:
            if site == "nikia":
                def _light_tube(st, pg, key):
                    _name, _host = self.TUBE[st]
                    if st == "eporner":
                        _txt = self._fetch("https://www.eporner.com/search/%s/%d/" % (quote(key), pg),
                                           _host + "/", timeout=4)
                    else:
                        _txt = self._fetch(self._tube_url(st, pg, key), _host + "/", timeout=4,
                                           ua=self.DUA if st == "xhamster" else self.UA)
                    return self._parse_tube(_txt, st)
                jobs = [
                    lambda: self._parse_teenxy(self._fetch(
                        self.HOST + "/search/Nikia/", self.HOST + "/", timeout=4)),
                    lambda: self._parse_teenxy(self._fetch(
                        self.HOST + "/search/Nikia%20WOWGIRLS/", self.HOST + "/", timeout=4)),
                    lambda: self._parse_teenxy(self._fetch(
                        self.HOST + "/search/Nikia/new/", self.HOST + "/", timeout=4)),
                    lambda: self._parse_porntrex(self._fetch(
                        "https://www.porntrex.com/search/Nikia/",
                        "https://www.porntrex.com/", timeout=4)),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xvideos.com/?k=Nikia+WOWGIRLS&p=0",
                        "https://www.xvideos.com/", timeout=4),
                        "https://www.xvideos.com", "XVideos"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xvideos.com/?k=Nikia&p=0",
                        "https://www.xvideos.com/", timeout=4),
                        "https://www.xvideos.com", "XVideos"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xvideos.com/?k=Nikia&p=1",
                        "https://www.xvideos.com/", timeout=4),
                        "https://www.xvideos.com", "XVideos"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xnxx.com/search/Nikia/0",
                        "https://www.xnxx.com/", timeout=4),
                        "https://www.xnxx.com", "XNXX"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xnxx.com/search/Nikia+WOWGIRLS/0",
                        "https://www.xnxx.com/", timeout=4),
                        "https://www.xnxx.com", "XNXX"),
                    lambda: self._parse_ph(self._fetch(
                        "https://www.pornhub.com/video/search?search=Nikia&page=1",
                        "https://www.pornhub.com/", ua=self.DUA, timeout=4)),
                    lambda: self._beeg_list(1, "nikia"),
                ] + [(lambda st=st: _light_tube(st, 1, "Nikia")) for st in self.TUBE] + [
                    lambda: _light_tube("xhamster", 2, "Nikia"),
                    lambda: _light_tube("youporn", 1, "Nikia Moore"),
                    lambda: _light_tube("eporner", 2, "Nikia"),
                ] + [(lambda h=h, l=l: self._txxx_list(1, key="Nikia", host=h, label=l))
                     for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                                  ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))] + [
                    lambda: self._txxx_list(2, key="Nikia", host="upornia.com", label="Upornia"),
                ]
                pool = []
                try:
                    from concurrent.futures import ThreadPoolExecutor, as_completed
                    ex = ThreadPoolExecutor(max_workers=28)
                    futs = [ex.submit(j) for j in jobs]
                    _t0 = time.time()
                    try:
                        for f in as_completed(futs, timeout=4.2):  # tv145:质量站慢,封顶略降
                            try:
                                pool += f.result() or []
                            except Exception:
                                pass
                            if time.time() - _t0 > 3.2 and len(pool) > 350:
                                break  # tv145:货真够才早出,防只剩spam站9条
                    except Exception:
                        pass
                    ex.shutdown(wait=False, cancel_futures=True)
                except Exception:
                    pass
                def _nikia_ok(v):
                    name = v.get("vod_name") or ""
                    low = name.lower()
                    m = re.search(r"\bnikia\b", low)
                    return bool(m and v.get("vod_pic") and len(name) <= 95 and m.start() <= 70)
                pool = [v for v in pool if _nikia_ok(v)]
                def _norm(name):
                    s = re.sub(r"[^a-z0-9 ]", " ", (name or "").lower())
                    s = re.sub(r"\b(wowgirls|promo|hottest|goldie|baby|full|hd|18|the|a|an)\b", " ", s)
                    return re.sub(r"\s+", " ", s).strip()
                def _rank(v):
                    low = v["vod_name"].lower()
                    return (0 if "wowgirls" in low else
                            1 if any(w in low for w in ("metart", "sexart", "hegre", "femjoy", "rylsky")) else 2)
                pool.sort(key=_rank)  # WOWGIRLS优先;大海报后置由分页层处理不埋没TEENXY
                _seen_name, _dedup = set(), []
                for v in pool:
                    _k = _norm(v["vod_name"])
                    if _k and _k in _seen_name:
                        continue  # 同一片跨站重复只留首条(优先序靠前者)
                    _seen_name.add(_k)
                    _dedup.append(v)
                vids = _dedup
                _end = True  # Nikia合并池一次出全
            elif site == "xv":
                if path == "home":
                    url = "https://www.xvideos.com/" if page <= 1 else \
                        "https://www.xvideos.com/new/%d" % (page - 1)
                else:
                    url = "https://www.xvideos.com/?k=%s&p=%d" % (quote(path), page - 1)
                vids = self._parse_xv(self._fetch_race(url, "https://www.xvideos.com/", marker="thumb-block"),
                                      "https://www.xvideos.com", "XVideos")
            elif site == "xnxx":
                if path == "all":
                    url = "https://www.xnxx.com/search/a/%d" % (page - 1)
                elif path == "home":
                    url = "https://www.xnxx.com/best/2026-12" if page <= 1 else \
                        "https://www.xnxx.com/search/asian/%d" % (page - 1)
                else:
                    url = "https://www.xnxx.com/search/%s/%d" % (quote(path), page - 1)
                vids = self._parse_xv(self._fetch_race(url, "https://www.xnxx.com/", marker="thumb-block"),
                                      "https://www.xnxx.com", "XNXX")
            elif site == "porntrex":
                base = "https://www.porntrex.com/" + path.strip("/") + "/"
                url = base if page <= 1 else base + "%d/" % page
                vids = self._parse_porntrex(self._fetch_race(url, "https://www.porntrex.com/", marker="video-item"))
            elif site == "ph":
                if path == "new":
                    url = "https://www.pornhub.com/video?o=cm&page=%d" % page
                elif path == "asian":
                    url = "https://www.pornhub.com/video?c=1&page=%d" % page
                elif path.startswith("search/"):
                    url = "https://www.pornhub.com/video/search?search=%s&page=%d" % (
                        quote(path[7:]), page)
                elif path.startswith("channel/"):
                    url = "https://www.pornhub.com/channels/%s?page=%d" % (path[8:], page)
                else:
                    url = "https://www.pornhub.com/video?o=mv&page=%d" % page
                vids = self._parse_ph(self._fetch_race(url, "https://www.pornhub.com/", marker="pcVideoListItem", ua=self.DUA))
            elif site in ("txxx", "hclips", "upornia", "hdzog"):
                hosts = {"txxx": ("txxx.com", "TXXX"), "hclips": ("hclips.com", "HClips"),
                         "upornia": ("upornia.com", "Upornia"), "hdzog": ("hdzog.com", "HDZog")}
                h, label = hosts[site]
                if path == "new":
                    vids = self._txxx_list(page, host=h, label=label)
                elif path == "asian":
                    vids = self._txxx_list(page, asian=True, host=h, label=label)
                else:
                    vids = self._txxx_list(page, key=path, host=h, label=label)
            elif site == "aijiao":
                vids = self._aijiao_list(page, path)
            elif site == "beeg":
                vids = self._beeg_list(page, path or "index")
            elif site == "cb":
                vids = self._cb_list(page, path or "all")
            elif site == "sc":
                vids = self._sc_list(page, path or "all")
            elif site in self.TUBE:
                if path == "new":
                    vids = self._tube_list(site, page)
                else:
                    vids = self._tube_list(site, page, key=path)
            elif tid in self.TEENXY_MERGE:
                _end = True  # 合并池一次出全
                if page > 1:
                    vids = []
                else:
                    def _q(q):
                        txt, fin, st = self._fetch_full(
                            "%s/search/%s/" % (self.HOST, quote(q)), self.HOST + "/")
                        if fin.rstrip("/").endswith("/404") or "404 Not Found" in txt:
                            return []
                        return self._parse_teenxy(txt)
                    try:
                        from concurrent.futures import ThreadPoolExecutor, as_completed
                        ex = ThreadPoolExecutor(max_workers=4)
                        futs = [ex.submit(_q, q) for q in self.TEENXY_MERGE[tid]]
                        try:
                            for f in as_completed(futs, timeout=6):
                                try:
                                    vids += f.result() or []
                                except Exception:
                                    pass
                        except Exception:
                            pass
                        ex.shutdown(wait=False, cancel_futures=True)
                    except Exception:
                        for q in self.TEENXY_MERGE[tid]:
                            vids += _q(q)
            else:  # teenxy
                path = (path or "search/Nikia").strip("/")
                url = "%s/%s/" % (self.HOST, path) if page <= 1 else \
                    "%s/%s/%d/" % (self.HOST, path, page)
                text, final, status = self._fetch_full(url, self.HOST + "/")
                if status == 404 or final.rstrip("/").endswith("/404") \
                        or "404 Not Found" in text or "Best teens of the week" in text:
                    vids = []
                    _end = True
                elif page > 1 and not final.rstrip("/").endswith("/%s/%d" % (path, page)):
                    vids = []  # 小分类第2页被重定向回第1页，锁页不冒充
                    _end = True
                else:
                    vids = self._parse_teenxy(text)
        except Exception:
            vids = []
        seen, seen_pic, uniq = set(), set(), []
        for v in vids:
            if v.get("vod_id") in seen:
                continue
            seen.add(v.get("vod_id"))
            pic = v.get("vod_pic") or ""
            if pic and pic in seen_pic:
                continue
            if pic:
                seen_pic.add(pic)
            uniq.append(v)
        vids = self._apply_filters(tid, site, path, uniq)
        pagecount = 999
        if site == "nikia" or tid in self.TEENXY_MERGE or tid == "cb|chinese":
            pagecount = 1  # 合并池一次出全，靠切片翻页，total报真数
        if tid == "cb|chinese":
            _end = True
        if not vids:
            pagecount = 999 if not _end else max(1, page - 1)
        elif page > 1:
            prev = Spider._cache.get("cat|%s|%s" % (tid, page - 1))
            if prev and prev[1].get("list"):
                prev_ids = {v["vod_id"] for v in prev[1]["list"]}
                if all(v["vod_id"] in prev_ids for v in vids):
                    vids, pagecount, _end = [], page - 1, True
        return {"list": vids, "page": page, "pagecount": pagecount, "_end": _end,
                "limit": 60, "total": 999999 if vids else 0}
    def _quality_lines(self, page, text=""):
        p = page or ""
        if p.startswith("cb|"):
            return [("直播流畅540P", "540"), ("直播高清720P", "720"), ("直播保底360P", "360")]
        if p.startswith("sc|"):
            return [("直播流畅480P", "480"), ("直播高清720P", "720"), ("直播保底240P", "240")]
        if "sunporno.com" in p:
            return [("480P单档", "480")]
        if "aijiaox.com" in p:
            return [("正片单档", "720")]
        if any(h in p for h in ("txxx.com", "hclips.com", "upornia.com", "hdzog.com", "pornzog.com")):
            return [("正片单档", "720")]  # KVS接口只有一档HQ文件,实测720/640不等不虚标
        if "teenxy.com" in p:
            return [("720P", "720"), ("流畅360P", "360")]
        if "elitebabes.com" in p:
            return [("720P", "720"), ("流畅360P", "360")]  # ri2000k=720/500k=360实测
        if any(h in p for h in ("xvideos.com", "xnxx.com")):
            return [("480P", "480"), ("流畅360P", "360")]  # 免费HLS实测最高480,不虚标1080/720
        if "xhamster.com" in p:
            return [("720P", "720"), ("480P", "480")]
        if any(h in p for h in ("porntrex.com", "pornone.com")):
            return [("流畅720P", "720"), ("高清1080P", "1080")]  # tv144:默认流畅档防卡,1080可选保留
        if any(h in p for h in ("pornhub.com", "youporn.com", "redtube.com", "tube8.com",
                                "thumbzilla.com", "eporner.com", "empflix.com",
                                "rule34video.com")) or p.startswith("beeg|"):
            return [("流畅720P", "720"), ("高清1080P", "1080"), ("480P", "480")]  # tv144:默认720流畅,1080/480可选
        return [("720P", "720")]
    def _detail_pic(self, page, pic):
        cached = Spider._pic_cache.get(page) or ""
        u = cached or self._shrink_pic(pic)
        if "pornone.com" in (page or "") and u:
            return re.sub(r"/d(\d+\.jpg)", r"/b\1", u)
        if str(page).startswith("sc|") and "-thumb-big" in u:
            return u.replace("-thumb-big", "")
        return u
    def detailContent(self, ids):
        page = ids[0] if ids else self.HOST + "/search/Nikia/"
        _dk = "detail|" + str(page)
        _hit = Spider._cache.get(_dk)
        if _hit and time.time() - _hit[0] < 1200:
            return _hit[1]
        title, pic, page_text = "", "", ""
        if page.startswith("beeg|"):
            title = "Beeg视频 " + page[5:]
        elif page.startswith("cb|"):
            title = page[3:] + " 直播间"
        elif page.startswith("sc|"):
            title = page[3:] + " 直播间"
        elif page in Spider._pic_cache:
            title = Spider._title_cache.get(page) or \
                page.rstrip("/").split("/")[-1].replace("-", " ").replace("_", " ").strip() or "视频"
            pic = Spider._pic_cache.get(page) or ""
        else:
            title = page.rstrip("/").split("/")[-1].replace("-", " ").replace("_", " ").strip() or "视频"
            try:
                ua = self.DUA if any(h in page for h in ("pornhub.com", "xhamster.com")) else self.UA
                if any(h in page for h in ("xvideos.com", "xnxx.com")):
                    text = self._fetch(page, page, ua=ua, tries=2, marker="setVideoHLS", timeout=3)
                else:
                    text = self._fetch(page, page, ua=ua, tries=1, minlen=2000, timeout=3)
                page_text = text or ""
                t = re.search(r'property="og:title" content="([^"]+)"', text or "")
                if t and not any(w in t.group(1).lower() for w in self.BLOCK_WORDS):
                    title = self._clean(t.group(1))
                pm = re.search(r'property="og:image" content="([^"]+)"', text or "")
                if pm and ".svg" not in pm.group(1):
                    pic = pm.group(1).replace("&amp;", "&")
            except Exception:
                pass
        lines = self._quality_lines(page, page_text)
        _site = ""
        for _h, _n in (("aijiaox.com", "爱交"), ("teenxy.com", "TEENXY"), ("xvideos.com", "XVideos"),
                       ("xnxx.com", "XNXX"), ("pornhub.com", "Pornhub"),
                       ("porntrex.com", "Porntrex"), ("youporn.com", "YouPorn"),
                       ("redtube.com", "RedTube"), ("tube8.com", "Tube8"),
                       ("thumbzilla.com", "Thumbzilla"), ("xhamster.com", "xHamster"),
                       ("elitebabes.com", "EliteBabes"), ("eporner.com", "Eporner"),
                       ("empflix.com", "EmpFlix"), ("pornone.com", "PornOne"),
                       ("sunporno.com", "SunPorno"), ("pornzog.com", "PornZog"),
                       ("rule34video.com", "Rule34"), ("txxx.com", "TXXX"),
                       ("hclips.com", "HClips"), ("upornia.com", "Upornia"),
                       ("hdzog.com", "HDZog")):
            if _h in page:
                _site = _n
                break
        if page.startswith("beeg|"):
            _site = "Beeg"
        if _site:
            lines = [(_site + "·" + n, q) for n, q in lines]
        _res = {"list": [{
            "vod_id": page, "vod_name": title[:80],
            "vod_pic": self._detail_pic(page, pic), "vod_remarks": "",
            "vod_actor": "", "vod_content": "",
            "vod_play_from": "$$$".join(n for n, _q in lines),
            "vod_play_url": "$$$".join("%s$%s|%s" % (n, page, q) for n, q in lines),
        }]}
        self._cache_put(_dk, _res)  # tv148:详情全缓存,播放界面重复打开秒开
        if not str(page).startswith(("cb|", "sc|")):
            try:
                import threading
                _part = _res["list"][0]["vod_play_url"].split("$$$")[0]
                _flag = _res["list"][0]["vod_play_from"].split("$$$")[0]
                def _preparse(part=_part, flag=_flag):
                    try:
                        _f, _r = part.split("$", 1)
                        self.playerContent(flag, _r, [])  # 真flag对齐缓存key，点播命中预解析秒出
                    except Exception:
                        pass
                threading.Thread(target=_preparse, daemon=True).start()
            except Exception:
                pass
        return _res
    def searchContent(self, key, quick, pg="1"):
        key = (key or "").strip()
        if not key:
            return {"list": [], "page": 1, "pagecount": 1, "limit": 60, "total": 0}
        try:
            spage = max(1, int(pg))
        except Exception:
            spage = 1
        if spage > 1:
            _hit = Spider._cache.get("search|%s" % key.lower())
            if _hit and time.time() - _hit[0] < 300:
                _all = _hit[1]
                return {"list": _all[(spage - 1) * 10:spage * 10], "page": spage,
                        "pagecount": max(spage, (len(_all) + 9) // 10),
                        "limit": 10, "total": len(_all)}  # tv141:搜索每页10
            spage = 1
        _en_map = {"中国": "chinese", "亚洲": "asian", "日本": "japanese", "韩国": "korean",
                   "泰国": "thai", "麻豆": "madou", "天美": "tianmei", "糖心": "tangxin",
                   "探花": "chinese", "自慰": "masturbation", "女同": "lesbian",
                   "人妖": "shemale", "双人": "couple", "孕妇": "pregnant", "丝袜": "stockings",
                   "按摩": "massage", "自拍": "amateur", "黑人": "ebony", "俄罗斯": "russian"}
        ekey = _en_map.get(key, key)
        _aijiao_map = {"麻豆": "madouchuanmei", "麻豆传媒": "madouchuanmei",
                       "天美": "tianmeichuanmei", "糖心": "tangxin", "糖心Vlog": "tangxin",
                       "饼干姐姐": "bingganjiejie", "玩偶姐姐": "hongkongdoll",
                       "中国": "tag:中国", "亚洲": "tag:亚洲"}
        aijiao_path = _aijiao_map.get(key, "tag:" + key)
        def job_teenxy():
            url = "%s/search/%s/" % (self.HOST, quote(ekey))
            text, final, status = self._fetch_full(url, self.HOST + "/", timeout=5)
            if status == 404 or final.rstrip("/").endswith("/404") \
                    or "404 Not Found" in text or "Best teens of the week" in text:
                return []
            return self._parse_teenxy(text)
        def job_tube(site):
            _name, host = self.TUBE[site]
            url = self._tube_url(site, 1, ekey)
            text = self._fetch(url, host + "/", timeout=5,
                               ua=self.DUA if site == "xhamster" else self.UA)
            items = self._parse_tube(text, site)
            if not items and site == "eporner":
                text = self._fetch("https://www.eporner.com/search/%s/1/" % quote(ekey),
                                   host + "/", timeout=5)
                items = self._parse_tube(text, site)
            return items
        def job_txxx(host, label):
            url = ("https://%s/api/videos2.php?params=86400/str/relevance/60/search..1.all..&s=%s"
                   % (host, quote(key)))
            raw = self._fetch(url, "https://%s/" % host, timeout=5)
            try:
                data = json.loads(raw)
            except Exception:
                return []
            items = []
            for v in data.get("videos") or []:
                title = self._clean(v.get("title") or "")
                if title and not any(w in title.lower() for w in self.BLOCK_WORDS):
                    items.append({"vod_id": "https://%s/videos/%s/%s/" % (host, v.get("video_id"), v.get("dir") or ""),
                                  "vod_name": title, "vod_pic": v.get("scr") or "",
                                  "vod_remarks": (label + " " + (v.get("duration") or "")).strip()})
            return items
        jobs = [
            lambda: self._aijiao_list(1, aijiao_path) or self._aijiao_list(1, aijiao_path),
            job_teenxy,
            lambda: self._parse_xv(self._fetch(
                "https://www.xvideos.com/?k=%s&p=0" % quote(key),
                "https://www.xvideos.com/", timeout=5), "https://www.xvideos.com", "XVideos"),
            lambda: self._parse_xv(self._fetch(
                "https://www.xnxx.com/search/%s/0" % quote(key),
                "https://www.xnxx.com/", timeout=5), "https://www.xnxx.com", "XNXX"),
            lambda: self._parse_porntrex(self._fetch(
                "https://www.porntrex.com/search/%s/" % quote(ekey),
                "https://www.porntrex.com/", timeout=5)),
            lambda: self._parse_ph(self._fetch(
                "https://www.pornhub.com/video/search?search=%s&page=1" % quote(key),
                "https://www.pornhub.com/", ua=self.DUA, timeout=5)),
            lambda: self._beeg_list(1, re.sub(r"\s+", "-", ekey.lower())),
            lambda: self._cb_list(1, "search:" + ekey),
            lambda: self._sc_list(1, "search:" + ekey),
        ] + [(lambda s=site: job_tube(s)) for site in self.TUBE] \
            + [(lambda h=h, l=l: job_txxx(h, l))
               for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                            ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))]
        results = [[] for _ in jobs]
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=25)
            fut_map = {ex.submit(j): i for i, j in enumerate(jobs)}
            _done, _t0 = 0, time.time()
            try:
                for f in as_completed(fut_map, timeout=8):
                    try:
                        results[fut_map[f]] = (f.result() or [])[:12]
                    except Exception:
                        results[fut_map[f]] = []
                    _done += 1
                    if _done >= 23 or (_done >= 20 and time.time() - _t0 >= 6):
                        break  # 等齐大半站就出,不等最慢2站拖满8秒
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            for i, j in enumerate(jobs):
                try:
                    results[i] = j() or []
                except Exception:
                    results[i] = []
        vids, seen, seen_pic = [], set(), set()
        for idx in range(12):
            for part in results:
                if idx >= len(part):
                    continue
                v = part[idx]
                if v.get("vod_id") in seen:
                    continue
                pic = v.get("vod_pic") or ""
                if pic and pic in seen_pic:
                    continue
                seen.add(v.get("vod_id"))
                if pic:
                    seen_pic.add(pic)
                vids.append(v)
        vids = self._shrink_list(vids, prio=0)
        self._pic_wait([Spider._pic_raw.get(v["vod_pic"], "") for v in vids[:10]], 0.6)  # tv154:搜索不等海报拖列表
        self._cache_put("search|%s" % key.lower(), vids)
        return {"list": vids[:10], "page": 1,
                "pagecount": max(1, (len(vids) + 9) // 10),
                "limit": 10, "total": len(vids)}  # tv141:搜索每页10
    def _direct_url(self, page_url, quality="720"):
        if self.isVideoFormat(page_url):
            return page_url
        text = self._fetch_race(page_url, page_url, minlen=2000, n=2)  # tv144直链兜底竞速
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        found = []
        for pat in [r'''(?:file|src|url|video_url|source)\s*[:=]\s*["']([^"']+\.(?:mp4|m3u8)[^"']*)["']''',
                    r'''["'](https?://[^"']+\.(?:mp4|m3u8)[^"']*)["']''']:
            for m in re.findall(pat, text, re.I):
                m = m.split(" ")[0].strip("\"'").replace("&#038;", "&")
                low = m.lower()
                if ".mp4/" in low and ".mp4/?" not in low and "get_file" not in low:
                    continue
                if any(w in low for w in ("preview", "trailer", "thumb", "_fb.mp4",
                                          "gallery", "plain/rs:fit", ".mp4.jpg")):
                    continue
                if low.split("?")[0].endswith((".jpg", ".png", ".webp")):
                    continue
                if m not in found:
                    found.append(m)
        if not found:
            return ""
        def score(u):
            s = 0
            if ".m3u8" in u.lower():
                s -= 10
            if quality in u:
                s -= 5
            return (s, -len(u))
        found.sort(key=score)
        return found[0]
    @staticmethod
    def _want_order(quality):
        try:
            q = int(quality)
        except Exception:
            q = 720
        tiers = [1080, 720, 540, 480, 360, 240]
        return [str(x) for x in [q] + [x for x in tiers if x < q] + [x for x in reversed(tiers) if x > q]]
    def _pick_variant(self, master_url, master_text, quality):
        """解析 master，选目标档 variant；没有该档取最接近的真实档。"""
        variants = []
        lines = (master_text or "").splitlines()
        for i, line in enumerate(lines):
            if line.startswith("#EXT-X-STREAM-INF"):
                res = re.search(r"RESOLUTION=(\d+)x(\d+)", line)
                name = re.search(r'NAME="?([^",]+)', line)
                height = int(res.group(2)) if res else 0
                if not height and name:
                    nm = re.search(r"(\d+)", name.group(1))
                    height = int(nm.group(1)) if nm else 0
                for j in range(i + 1, min(i + 3, len(lines))):
                    u = lines[j].strip()
                    if u and not u.startswith("#"):
                        if "av1" not in u.lower() and "h265" not in u.lower() \
                                and "hevc" not in u.lower():
                            variants.append((height, urljoin(master_url, u)))
                        break
        if not variants:
            return master_url
        try:
            want = int(quality)
        except Exception:
            want = 720
        exact = [u for h, u in variants if h == want]
        if exact:
            return exact[0]
        below = [(h, u) for h, u in variants if 0 < h < want]
        if below:
            return max(below)[1]
        above = [(h, u) for h, u in variants if h > want]
        if above:
            return min(above)[1]
        return variants[-1][1]
    _play_locks = {}
    def playerContent(self, flag, id, vipFlags):
        _pk = "play|%s|%s" % (flag, id)
        live = str(id).startswith(("cb|", "sc|"))
        if not live:
            _hit = Spider._cache.get(_pk)
            if _hit and time.time() - _hit[0] < 420:  # tv153:播放直链缓存420秒,重复点播秒起
                return _hit[1]
            _ev = Spider._play_locks.get(_pk)
            if _ev is not None:
                _ev.wait(5)  # tv148
                _hit = Spider._cache.get(_pk)
                if _hit and time.time() - _hit[0] < 420:  # tv153:播放直链缓存420秒,重复点播秒起
                    return _hit[1]
            import threading
            _ev = threading.Event()
            Spider._play_locks[_pk] = _ev
        try:
            _res = self._player_once(flag, id, vipFlags)
        finally:
            if not live:
                Spider._play_locks.pop(_pk, None)
                _ev.set()
        if _res.get("url") and not live:
            self._cache_put(_pk, _res)
        return _res
    def _player_once(self, flag, id, vipFlags):
        page = id or self.HOST
        quality = "720"
        if "|" in page and not page.startswith(("beeg|", "cb|", "sc|")):
            page, quality = page.rsplit("|", 1)
        elif page.startswith(("beeg|", "cb|", "sc|")) and page.count("|") >= 2:
            page, quality = page.rsplit("|", 1)
        _fq = re.search(r"(1080|720|540|480|360|240)P", flag or "")
        if _fq:
            quality = _fq.group(1)
        headers = {"User-Agent": self.UA, "Referer": page if page.startswith("http") else self.HOST + "/"}
        def ok(url, hdr=None):
            return {"parse": 0, "jx": 0, "playUrl": "", "url": url, "header": hdr or headers}
        try:
            if page.startswith("beeg|"):
                u = self._beeg_play(page[5:], quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://beeg.com/"})
            elif page.startswith("cb|"):
                u = self._cb_play(page[3:], quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://chaturbate.com/"})
            elif page.startswith("sc|"):
                u = self._sc_play(page[3:], quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://stripchat.com/"})
            elif "xvideos.com" in page or "xnxx.com" in page:
                u = self._xv_play(page, quality)
                if u:
                    return ok(u)
            elif "pornhub.com" in page:
                u = self._ph_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif any(h in page for h in ("redtube.com", "youporn.com", "tube8.com", "thumbzilla.com")):
                u = self._mg_play(page, quality)
                if u:
                    return ok(u)
            elif "xhamster.com" in page:
                u = self._xhamster_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif "rule34video.com" in page:
                u = self._rule34_play(page, quality)
                if u:
                    return ok(u)
            elif "elitebabes.com" in page:
                u = self._elite_play(page, quality)
                if u:
                    return ok(u)
            elif "eporner.com" in page:
                u = self._eporner_play(page, quality)
                if u:
                    return ok(u)
            elif "empflix.com" in page:
                u = self._empflix_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA})
            elif "pornone.com" in page:
                u = self._pornone_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA})
            elif "sunporno.com" in page:
                u = self._sunporno_play(page)
                if u:
                    return ok(u)
            elif "pornzog.com" in page:
                u = self._pornzog_play(page)
                if u:
                    return ok(u, {"User-Agent": self.UA})  # 关键：不带Referer
            elif "porntrex.com" in page:
                u = self._porntrex_play(page, quality)
                if u:
                    return ok(u)
            elif any(h in page for h in ("txxx.com", "hclips.com", "upornia.com", "hdzog.com",
                                         "videotxxx.com")):
                u = self._txxx_direct(page)
                if u:
                    return ok(u, {"User-Agent": self.UA})
            elif "teenxy.com" in page:
                u = self._teenxy_play(page, quality)
                if u:
                    return ok(u)
            elif "aijiaox.com" in page:
                u = self._aijiao_play(page)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://aijiaox.com/"})
        except Exception:
            pass
        if page.startswith(("beeg|", "cb|", "sc|")):
            return {"parse": 1, "jx": 0, "playUrl": "", "url": "", "header": headers}
        direct = self._direct_url(page, quality)
        if direct and direct.startswith("http"):
            return ok(direct)
        return {"parse": 1, "jx": 0, "playUrl": "", "url": page, "header": headers}
    def _xv_play(self, page, quality):
        text = self._fetch_race(page, page, marker="setVideoHLS")
        text = (text or "").replace("\\/", "/")
        m = re.search(r"setVideoHLS\('([^']+)'\)", text)
        if not m:
            m = re.search(r'(https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*)', text)
            if not m:
                return ""
            master = m.group(1)
        else:
            master = m.group(1)  # 含逗号token完整保留
        return master  # tv153:少抓一跳选档,master给播放器自适应起播快
    def _ph_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".m3u8", ua=self.DUA)
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        urls = sorted(set(re.findall(r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*', text)))
        urls = [u for u in urls if "preview" not in u.lower()]
        if not urls:
            return ""
        master = ""
        for want in self._want_order(quality):
            pick = [u for u in urls if want + "P" in u.upper()]
            if pick:
                master = pick[0]
                break
        master = master or urls[0]
        return master  # tv153:少抓一跳选档,master给播放器自适应起播快
    def _mg_play(self, page, quality):
        """RedTube/YouPorn/Tube8/Thumbzilla：mediaDefinitions 差一跳取真HLS。
        tv140:令牌绑页面session cookie,同session抓页+跳链;
        tv144:3个新session并行竞速破年龄墙随机版(串行重试最慢12秒),先通先播。"""
        def _one():
            try:
                sess = self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.UA, "Referer": page}, timeout=(2, 4))
                text = (r.text or "").replace("\\/", "/").replace("&amp;", "&")
                m = re.search(r'mediaDefinitions?"?\s*:\s*(\[.*?\])\s*[,}]', text, re.S)
                if not m:
                    return ""
                defs = json.loads(m.group(1))
                hop = ""
                for d in defs:
                    if d.get("format") == "hls" and d.get("videoUrl"):
                        hop = d["videoUrl"]
                        break
                if not hop:
                    for d in defs:
                        if d.get("videoUrl"):
                            hop = d["videoUrl"]
                            break
                if not hop:
                    return ""
                hop = urljoin(page, hop)
                rr = sess.get(hop, headers={"User-Agent": self.UA, "Referer": page}, timeout=(2, 4))
                raw = (rr.text or "").replace("\\/", "/")
                arr = json.loads(raw)
                if isinstance(arr, dict):
                    arr = [arr]
                cands = [(str(d.get("quality") or d.get("height") or ""), d.get("videoUrl") or "")
                         for d in arr if isinstance(d, dict) and d.get("videoUrl")]
                if not cands:
                    return ""
                master = ""
                for want in self._want_order(quality):
                    for q, u in cands:
                        if q == want:
                            master = urljoin(page, u)
                            break
                    if master:
                        break
                master = master or urljoin(page, cands[0][1])
                return master  # tv153:少抓一跳选档起播快
            except Exception:
                return ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_one) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=9):
                    try:
                        u = f.result()
                    except Exception:
                        u = ""
                    if u:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return u
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            u = _one()
            if u:
                return u
        text = self._fetch_race(page, page, marker="mediaDefinition")
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        m = re.search(r'mediaDefinitions?"?\s*:\s*(\[.*?\])\s*[,}]', text, re.S)
        if not m:
            return ""
        try:
            defs = json.loads(m.group(1))
        except Exception:
            return ""
        hop = ""
        for d in defs:
            if d.get("format") == "hls" and d.get("videoUrl"):
                hop = d["videoUrl"]
                break
        if not hop:
            for d in defs:
                if d.get("videoUrl"):
                    hop = d["videoUrl"]
                    break
        if not hop:
            return ""
        hop = urljoin(page, hop)
        raw = self._fetch(hop, page, tries=2)
        try:
            arr = json.loads(raw)
        except Exception:
            return hop if ".m3u8" in hop else ""
        if isinstance(arr, dict):
            arr = [arr]
        cands = [(str(d.get("quality") or ""), d.get("videoUrl") or "")
                 for d in arr if isinstance(d, dict) and d.get("videoUrl")]
        if not cands:
            return ""
        master = ""
        for want in self._want_order(quality):
            for q, u in cands:
                if q == want:
                    master = urljoin(page, u)
                    break
            if master:
                break
        master = master or urljoin(page, cands[0][1])
        return master  # tv153:少抓一跳选档起播快
    def _xhamster_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".m3u8", ua=self.DUA)
        text = (text or "").replace("\\/", "/")
        masters = re.findall(r"https://video-nss[a-z-]*\.xhcdn\.com/[^\"']+\.m3u8[^\"']*", text)
        masters = [u.split(" ")[0].strip("\"'") for u in masters]  # 逗号保留
        if masters:
            return masters[0]  # tv153:少抓一跳选档起播快
        mp4 = re.findall(r"https://video[^\"']*\.xhcdn\.com/[^\"']+\.mp4[^\"']*", text)
        mp4 = [u for u in mp4 if "trailer" not in u.lower() and "thumb" not in u.lower()]
        if not mp4:
            return ""
        def _h(u):
            mm = re.search(r"(\d+)p\.h264\.mp4|/(\d+)p\.mp4", u)
            return int(mm.group(1) or mm.group(2)) if mm else 0
        mp4 = sorted(set(mp4), key=_h, reverse=True)  # 回退取最高档，不拿144p冒充1080
        try:
            want = int(quality)
        except Exception:
            want = 1080
        for u in mp4:
            if _h(u) <= want:
                return u
        return mp4[-1]
    def _resolve_getfile(self, page, extract):
        """令牌绑session的get_file：复用detail缓存页+共享session取链，跟跳转拿CDN终址。"""
        for _try in range(2):
            sess = self._session()
            try:
                if _try == 0:
                    text = self._fetch_race(page, page, marker="get_file")
                else:
                    r = sess.get(page, headers={"User-Agent": self.UA, "Referer": page}, timeout=4)
                    text = r.text or ""
                text = (text or "").replace("\\/", "/").replace("&amp;", "&")
                url = extract(text)
                if not url:
                    continue
                rr = sess.get(url, headers={"User-Agent": self.UA, "Referer": page},
                              timeout=4, stream=True, allow_redirects=False)
                loc, status = rr.headers.get("Location") or "", rr.status_code
                rr.close()
                if loc:
                    return loc
                if status in (200, 206):
                    return url
            except Exception:
                continue
        return ""
    def _rule34_play(self, page, quality):
        def extract(text):
            urls = re.findall(r"https://rule34video\.com/get_file/[^\"']+?\.mp4/\?v-acctoken=[^\"']+", text)
            urls = [u for u in urls if "_preview" not in u and "download=true" not in u]
            for want in self._want_order(quality):
                pick = [u for u in urls if "_%sp" % want in u]
                if pick:
                    return pick[0]
            return urls[0] if urls else ""
        last = [""]
        def _one():
            u = self._resolve_getfile(page, extract)
            if not u:
                return ""
            last[0] = u
            try:
                import requests
                r = requests.get(u, headers={"User-Agent": self.UA, "Referer": page,
                                              "Range": "bytes=0-32767"},
                                 timeout=3, stream=True)
                ok = r.status_code in (200, 206)
                r.close()
                return u if ok else ""
            except Exception:
                return ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_one) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=12):
                    try:
                        u = f.result()
                    except Exception:
                        u = ""
                    if u:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return u
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            u = _one()
            if u:
                return u
        return last[0]
    def _elite_play(self, page, quality="720"):
        text = self._fetch_race(page, page, marker="media.elitebabes.com")
        pairs = [(int(m.group(2)), m.group(1)) for m in re.finditer(
            r"(https://media\.elitebabes\.com/videos/[^\"']+\.mp4\?ri=(\d+)k[^\"']*)", text or "")]
        if not pairs:
            return ""
        want_ri = 2000 if quality in ("1080", "720") else 500 if quality in ("480", "360") else 250
        exact = [u for ri, u in pairs if ri == want_ri]
        pick = exact[0] if exact else (max(pairs)[1] if want_ri >= 2000 else min(pairs, key=lambda x: abs(x[0]-want_ri))[1])
        return pick.replace("&amp;", "&").replace("&#038;", "&").replace("&#38;", "&")
    def _eporner_play(self, page, quality):
        text = self._fetch_race(page, page, marker="EP.video.player", minlen=50000)
        vid_m = re.search(r"EP\.video\.player\.vid\s*=\s*'(\w+)'", text or "")
        hash_m = re.search(r"EP\.video\.player\.hash\s*=\s*'([0-9a-f]{32})'", text or "")
        if not vid_m or not hash_m:
            return ""
        h = hash_m.group(1)
        def b36(n):
            digs = "0123456789abcdefghijklmnopqrstuvwxyz"
            out = ""
            while n:
                n, r = divmod(n, 36)
                out = digs[r] + out
            return out or "0"
        hash36 = "".join(b36(int(h[i:i + 8], 16)) for i in (0, 8, 16, 24))
        api = ("https://www.eporner.com/xhr/video/%s?hash=%s&domain=www.eporner.com"
               "&pixelRatio=1&playerWidth=1280&playerHeight=720&fallback=false&embed=false"
               "&supportedFormats=hls,mp4&_=%d" % (vid_m.group(1), hash36, int(time.time() * 1000)))
        raw = self._fetch(api, page, headers={"X-Requested-With": "XMLHttpRequest"}, tries=2)
        try:
            data = json.loads(raw)
        except Exception:
            return ""
        sources = (data.get("sources") or {})
        mp4 = sources.get("mp4") or {}
        best = ""
        for want in self._want_order(quality):
            for _k, v in mp4.items():
                if isinstance(v, dict) and str(v.get("labelShort") or "").startswith(want):
                    return v.get("src") or ""
        for _k, v in mp4.items():
            if isinstance(v, dict) and v.get("src"):
                best = v["src"]
        if best:
            return best
        hls = sources.get("hls") or {}
        auto = hls.get("auto") or {}
        return auto.get("src") or ""
    def _empflix_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".mp4")
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        pairs = []
        for m in re.finditer(r"(https://[^\"']*empflix\.com/[^\"']*?-(\d+)p\.mp4\?[^\"']+)", text):
            url = m.group(1).split(" ")[0].strip("\"'")
            if "trailer" not in url.lower():
                pairs.append((int(m.group(2)), url))  # secure=...,timestamp 完整保留
        if not pairs:
            return ""
        try:
            want = int(quality)
        except Exception:
            want = 720
        exact = [u for h, u in pairs if h == want]
        if exact:
            return exact[0]
        below = [(h, u) for h, u in pairs if h < want]
        if below:
            return max(below)[1]
        return min(pairs)[1]
    def _pornone_play(self, page, quality):
        text = self._fetch_race(page, page, marker="vid2")
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        urls = re.findall(r"https://s\d+\.pornone\.com/vid2/[^\"']+?\.mp4[^\"']*", text)
        urls = [u.split(" ")[0].strip("\"'") for u in urls]
        if not urls:
            return ""
        for want in (("1920x1080" if quality == "1080" else "720x"), "1920x1080", "720x"):
            pick = [u for u in urls if want in u]
            if pick:
                return pick[0]
        return urls[0]
    def _sunporno_play(self, page):
        def extract(text):
            m = re.search(r"video_url\s*:\s*'(https://www\.sunporno\.com/get_file/[^']+)'", text)
            if m:
                return m.group(1)
            urls = re.findall(r"https://www\.sunporno\.com/get_file/[^\"']+", text)
            urls = [u for u in urls if "_preview" not in u and "login" not in u]
            return urls[0] if urls else ""
        return self._resolve_getfile(page, extract)
    def _pornzog_play(self, page):
        text = self._fetch_race(page, page, marker="/embed/")
        m = re.search(r"https://([a-z0-9.-]+)//?embed/(\d+)", text or "")
        if not m:
            return ""
        host, vid = m.group(1), m.group(2)
        return self._embed_direct(host, vid)
    def _embed_direct(self, host, vid):
        raw = self._fetch_race("https://%s/api/videofile.php?video_id=%s&lifetime=8640000" % (host, vid),
                               "https://%s/" % host, marker="video_url", n=2)
        try:
            data = json.loads(raw)
        except Exception:
            return ""
        look = {"Ѕ": "S", "І": "I", "Ј": "J", "А": "A", "В": "B", "Е": "E", "К": "K",
                "М": "M", "Н": "H", "О": "O", "Р": "P", "С": "C", "Т": "T", "Х": "X",
                "а": "a", "е": "e", "о": "o", "р": "p", "с": "c", "у": "y", "х": "x",
                "~": "=", ",": "+"}
        for f in data or []:
            enc = f.get("video_url") or ""
            if not enc:
                continue
            try:
                dec = base64.b64decode("".join(look.get(ch, ch) for ch in enc)).decode("utf-8", "ignore")
            except Exception:
                continue
            dec = dec.replace(".mp4/>", ".mp4/?")
            if dec.startswith("/get_file/"):
                url = "https://" + host + dec
                try:
                    sess = self._session()
                    rr = sess.get(url, headers={"User-Agent": self.UA,
                                                "Referer": "https://" + host + "/"},
                                  timeout=3, stream=True, allow_redirects=False)
                    loc, status = rr.headers.get("Location") or "", rr.status_code
                    rr.close()
                    if loc.startswith("http"):
                        return loc
                    if status in (200, 206):
                        return url
                except Exception:
                    pass
                return url
        return ""
    def _txxx_direct(self, page):
        m = re.search(r"/videos/(\d+)/", page)
        if not m:
            return ""
        host_m = re.search(r"https?://([^/]+)/", page)
        if not host_m:
            return ""
        return self._embed_direct(host_m.group(1), m.group(1))
    def _porntrex_play(self, page, quality):
        for _try in range(2):
            sess = self._session()
            try:
                if _try == 0:
                    text = self._fetch_race(page, "https://www.porntrex.com/", marker="get_file", minlen=2000, n=2)  # tv144竞速,失败有第二轮同session兜底
                else:
                    r = sess.get(page, headers={"User-Agent": self.UA,
                                                "Referer": "https://www.porntrex.com/"}, timeout=4)
                    text = r.text or ""
                text = (text or "").replace("\\/", "/").replace("&amp;", "&")
                mp4 = [u.split(" ")[0].strip("\"'") for u in
                       re.findall(r"https?://[^\s\"'<>]+\.mp4[^\s\"'<>]*", text)
                       if "preview" not in u.lower() and "get_file" in u]
                if not mp4:
                    continue
                pick = ""
                for want in self._want_order(quality):
                    cands = [u for u in mp4 if "_%sp" % want in u]
                    if cands:
                        pick = cands[0]
                        break
                if not pick:
                    pick = mp4[-1]
                rr = sess.get(pick, headers={"User-Agent": self.UA, "Referer": page,
                                             "Range": "bytes=0-1023"}, timeout=4, stream=True)
                final, status = rr.url, rr.status_code
                rr.close()
                if status in (200, 206) and final.startswith("http"):
                    return final
            except Exception:
                continue
        return ""
    def _teenxy_play(self, page, quality):
        headers = {"User-Agent": self.UA, "Referer": page,
                   "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"}
        for _ in range(2):
            sess = self._session()
            try:
                text = self._fetch_race(page, page, marker="get_file", timeout=3)
                text = (text or "").replace("\\/", "/").replace("&amp;", "&")
                cands = [urljoin(self.HOST + "/", u)
                         for u in re.findall(r'["\']([^"\']*get_file[^"\']*)["\']', text)
                         if "preview" not in u.lower()]
                if not cands:
                    continue
                mr = sess.get(cands[0], headers=headers, timeout=3)
                master_url, master_text = mr.url, mr.text or ""
                if "#EXTM3U" in master_text:
                    return master_url  # tv153:master直接给播放器自适应,少一跳
                if ".mp4" in master_url:
                    return master_url
            except Exception:
                continue
        return ""
    def _beeg_list(self, page, slug):
        slug = (slug or "index").strip().lower()
        url = "https://store.externulls.com/tag/videos/%s?limit=32&offset=%d" % (
            quote(slug), (max(1, page) - 1) * 32)
        raw = self._fetch(url, "https://beeg.com/", tries=2,
                          headers={"Origin": "https://beeg.com"})
        try:
            data = json.loads(raw)
        except Exception:
            return []
        if not isinstance(data, list):
            return []
        items = []
        for f in data:
            if not isinstance(f, dict):
                continue
            file_obj = f.get("file") or {}
            fid = file_obj.get("id") or f.get("id")
            if not fid:
                continue
            title = ""
            for d in (file_obj.get("data") or []):
                if isinstance(d, dict) and d.get("cd_column") == "sf_name":
                    title = self._clean(d.get("cd_value") or "")
                    break
            if not title:
                title = "Beeg视频 %s" % fid
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            offset = 0
            try:
                thumbs = ((f.get("fc_facts") or [{}])[0].get("fc_thumbs") or [0])
                offset = thumbs[len(thumbs) // 2]
            except Exception:
                offset = 0
            dur = file_obj.get("fl_duration") or f.get("fl_duration") or 0
            items.append({
                "vod_id": "beeg|%s" % fid, "vod_name": title,
                "vod_pic": "https://thumbs.externulls.com/videos/%s/%s.webp?size=640x360" % (fid, offset),
                "vod_remarks": ("Beeg %d:%02d" % (dur // 60, dur % 60)) if dur else "Beeg",
            })
        return items
    def _beeg_play(self, fid, quality):
        raw = self._fetch_race("https://store.externulls.com/video/play_url/%s" % fid,
                               "https://beeg.com/", marker=".m3u8", n=2)  # tv144竞速取播放地址
        path = (raw or "").strip().strip("\"'")
        if not path or ".m3u8" not in path:
            return ""
        master = path if path.startswith("http") else "https://video.beeg.com/" + path.lstrip("/")
        return master  # tv153:少抓一跳选档起播快
    def _cb_list(self, page, kind):
        def _rooms(params):
            for _host in ("zh.chaturbate.com", "chaturbate.global", "cb.xxx", "chaturbate.com"):
                raw = self._fetch("https://%s/api/ts/roomlist/room-list/?" % _host + params,
                                  "https://%s/" % _host, tries=1, timeout=4, headers={
                                      "Accept": "application/json",
                                      "X-Requested-With": "XMLHttpRequest"})
                try:
                    _r = json.loads(raw).get("rooms") or []
                except Exception:
                    _r = []
                if _r:
                    return _r
            return []
        if kind == "chinese" and page > 1:
            return []  # 合并池在第1页，靠切片翻页
        if kind == "chinese":
            room_list, seen_u = [], set()
            _params = ("limit=90&offset=0&keywords=chinese",
                       "limit=90&offset=0&keywords=chinese%20girl",
                       "limit=90&offset=0&regions=AS",
                       "limit=90&offset=90&regions=AS",
                       "limit=90&offset=180&regions=AS")
            try:
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor(max_workers=5) as _ex:
                    _all = list(_ex.map(_rooms, _params))
            except Exception:
                _all = [_rooms(x) for x in _params]
            for _rooms_list in _all:
                for room in _rooms_list:
                    u = room.get("username") or ""
                    if u and u not in seen_u:
                        seen_u.add(u)
                        room_list.append(room)
        else:
            params = "limit=90&offset=%d" % ((max(1, page) - 1) * 90)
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
            elif kind.startswith("search:"):
                params += "&keywords=" + quote(kind[7:])
            room_list = _rooms(params)
        items = []
        for room in room_list:
            if room.get("current_show") != "public" or room.get("has_password"):
                continue
            if kind == "chinese":
                tags = " ".join(str(x) for x in (room.get("tags") or [])).lower()
                if not ("chinese" in tags or "china" in tags
                        or (room.get("country") or "").upper() in ("CN", "TW", "HK")
                        or "china" in (room.get("username") or "").lower()):
                    continue
            user = room.get("username") or ""
            if not user:
                continue
            subject = self._clean(room.get("room_subject") or "")
            title = user + (" · " + subject if subject else "")
            items.append({"vod_id": "cb|%s" % user, "vod_name": title,
                          "vod_pic": room.get("img") or "",
                          "vod_remarks": "Chaturbate直播 %s人" % (room.get("num_users") or 0)})
            if len(items) >= 60:
                break
        return items
    def _cb_play(self, user, quality="540"):
        raw = self._fetch("https://chaturbate.com/get_edge_hls_url_ajax/",
                          "https://chaturbate.com/%s/" % user, tries=2,
                          data={"room_slug": user},
                          headers={"X-Requested-With": "XMLHttpRequest"})
        try:
            data = json.loads(raw)
        except Exception:
            data = {}
        if not data.get("url"):
            raw = self._fetch("https://chaturbate.global/get_edge_hls_url_ajax/",
                              "https://chaturbate.global/%s/" % user, tries=1, timeout=8,
                              data={"room_slug": user},
                              headers={"X-Requested-With": "XMLHttpRequest"})
            try:
                data = json.loads(raw)
            except Exception:
                return ""
        master = data.get("url") or ""
        if master and ".m3u8" in master:
            mtext = self._fetch(master, "https://chaturbate.com/", timeout=3)
            if "#EXT-X-STREAM-INF" in (mtext or ""):
                return self._pick_variant(master, mtext, quality if quality in ("720", "540", "360") else "540")
        return master
    def _sc_models(self, offset, primary="girls"):
        uniq = "".join(random.choices(string.ascii_lowercase + string.digits, k=16))
        def one(mirror):
            url = ("%s/api/front/models?uniq=%s&limit=60&offset=%d&primaryTag=%s"
                   "&sortBy=trending&parentTag=%s" % (mirror, uniq, offset, primary, primary))
            raw = self._fetch(url, mirror + "/", timeout=3)
            try:
                return json.loads(raw).get("models") or []
            except Exception:
                return []
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(one, m) for m in self.SC_MIRRORS[:3]]
            try:
                for f in as_completed(futs, timeout=4):
                    models = f.result() or []
                    if models:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return models
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        for mirror in self.SC_MIRRORS[3:]:
            models = one(mirror)
            if models:
                return models
        return []
    def _sc_list(self, page, kind):
        page = max(1, page)
        if kind in ("all", "female"):
            models = self._sc_models((page - 1) * 60, "girls")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        if kind == "couple":
            models = self._sc_models((page - 1) * 60, "couples")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        if kind == "trans":
            models = self._sc_models((page - 1) * 60, "trans")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        want_countries = {"chinese": ("cn", "tw"), "asia": ("cn", "tw", "jp", "kr", "vn", "th", "ph", "id", "my")}.get(kind)
        keyword = kind[7:].lower() if kind.startswith("search:") else ""
        out, seen = [], set()
        start_offset = (page - 1) * 240
        batches = []
        try:
            from concurrent.futures import ThreadPoolExecutor
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(self._sc_models, start_offset + i * 60, "girls")
                    for i in range(6)]
            for f in futs:
                try:
                    batches.append(f.result(timeout=5) or [])
                except Exception:
                    batches.append([])
                if sum(1 for b in batches for m in b
                       if not want_countries or (m.get("country") or "").lower() in want_countries) >= 18:
                    break
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            batches = [self._sc_models(start_offset, "girls")]
        for models in batches:
            if not models:
                continue
            for m in models:
                item = self._sc_item(m)
                if not item or item["vod_id"] in seen:
                    continue
                if want_countries and (m.get("country") or "").lower() not in want_countries:
                    continue
                if keyword:
                    hay = ((m.get("username") or "") + " " +
                           " ".join(str(t) for t in (m.get("tags") or []))).lower()
                    if keyword not in hay:
                        continue
                seen.add(item["vod_id"])
                out.append(item)
                if len(out) >= 18:
                    break
            if len(out) >= 18:
                break
        return out[:60]
    def _sc_item(self, m):
        if not isinstance(m, dict):
            return None
        if m.get("status") not in (None, "public"):
            return None
        uid = m.get("id") or m.get("streamName") or ""
        user = m.get("username") or str(uid)
        if not uid:
            return None
        pic = m.get("previewUrlThumbSmall") or m.get("previewUrlThumbBig") or ""
        return {"vod_id": "sc|%s" % uid, "vod_name": user,
                "vod_pic": pic,
                "vod_remarks": "Stripchat直播 %s" % (m.get("country") or "")}
    def _sc_variant(self, uid, quality):
        """返回 (variant_url, pkey)。ADVERT时换pkey重试。"""
        for suffix in ("com", "org", "net", "media"):
            master = "https://edge-hls.doppiocdn.%s/hls/%s/master/%s_auto.m3u8" % (suffix, uid, uid)
            mtext = self._fetch(master, "https://stripchat.com/", timeout=4)
            psch = re.findall(r"#EXT-X-MOUFLON:PSCH:v2:([^\s]+)", mtext or "")
            usable = [p for p in psch if p in self.SC_KEY_MAP]
            for pkey in usable:
                mt2 = self._fetch(master + "?psch=v2&pkey=" + pkey,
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
                    variants = [("", l.strip()) for l in lines if l.strip().startswith("http")]
                if not variants:
                    continue
                pick = ""
                if quality in ("1080", "720", "480", "240"):
                    pick = next((u for _l, u in variants if "_%sp" % quality in u), "")
                    if not pick and quality in ("1080", "720"):
                        pick = next((u for _l, u in variants if "_720p" in u), "")
                if not pick:
                    def height(pair):
                        mm = re.search(r"RESOLUTION=\d+x(\d+)", pair[0])
                        return int(mm.group(1)) if mm else 0
                    pick = max(variants, key=height)[1] if quality == "source" else variants[0][1]
                vtext = self._fetch(pick, "https://stripchat.com/", timeout=4)
                if "ADVERT" in vtext or "MOUFLON:URI" not in vtext:
                    continue
                return pick, pkey
        return "", ""
    def _sc_play(self, uid, quality):
        variant, pkey = self._sc_variant(uid, quality)
        if not variant:
            return ""
        proxy = self._proxy_base()
        sep = "&" if "?" in proxy else "?"
        return "%s%surl=%s&pkey=%s&type=m3u8" % (
            proxy, sep, quote(base64.b64encode(variant.encode()).decode()), pkey)  # 无localProxy的壳子回退直给variant（广告/加密分片风险，公告已注明）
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
    def localProxy(self, param):
        try:
            if isinstance(param, str):
                from urllib.parse import parse_qs
                param = {k: v[0] for k, v in parse_qs(param).items()}
            param = param or {}
            url = base64.b64decode(param.get("url") or "").decode()
            if param.get("type") == "pic":  # tv149:海报代理,带Referer抓取+缓存,壳子串行拿本地秒出
                return self._pic_fetch(url)
            if param.get("type") == "img":  # tv152:爱交海报走统一预取/解密缓存
                if url in getattr(Spider, "_img_cache", {}):
                    return Spider._img_cache[url]
                self._pic_enqueue(["img:" + url], prio=0)
                self._pic_wait(["img:" + url], 2.0)
                return getattr(Spider, "_img_cache", {}).get(url) or self._img_fetch(url)
            pkey = param.get("pkey") or ""
            pdkey = self.SC_KEY_MAP.get(pkey)
            if not url or not pdkey:
                return [502, "text/plain", "bad param"]
            text = self._fetch(url, "https://stripchat.com/", timeout=4)
            if "ADVERT" in text or "MOUFLON:URI" not in text:
                return [502, "text/plain", "advert/offline"]
            return [200, "application/vnd.apple.mpegurl", self._sc_rewrite(text, pdkey)]
        except Exception:
            return [502, "text/plain", "proxy error"]
    TUBE = {
        "youporn": ("YouPorn", "https://www.youporn.com"),
        "redtube": ("RedTube", "https://www.redtube.com"),
        "tube8": ("Tube8", "https://www.tube8.com"),
        "thumbzilla": ("Thumbzilla", "https://www.thumbzilla.com"),
        "eporner": ("Eporner", "https://www.eporner.com"),
        "pornone": ("PornOne", "https://pornone.com"),
        "xhamster": ("xHamster", "https://xhamster.com"),
        "sunporno": ("SunPorno", "https://www.sunporno.com"),
        "empflix": ("EmpFlix", "https://www.empflix.com"),
        "pornzog": ("PornZog", "https://pornzog.com"),
        "rule34": ("Rule34Video", "https://rule34video.com"),
        "elitebabes": ("EliteBabes", "https://www.elitebabes.com"),
    }
    def _tube_url(self, site, page, key):
        q = quote(key or "")
        if site == "youporn":
            if key is None:
                return "https://www.youporn.com/?page=%d" % page
            if key.startswith("model/"):
                return "https://www.youporn.com/pornstar/%s/?page=%d" % (key[6:], page)
            if key.startswith("channel/"):
                return "https://www.youporn.com/channel/%s/?page=%d" % (key[8:], page)
            return "https://www.youporn.com/search/?query=%s&page=%d" % (q, page)
        if site == "redtube":
            if key is None:
                return "https://www.redtube.com/newest?page=%d" % page
            if key.startswith("model/"):
                return "https://www.redtube.com/pornstar/%s?page=%d" % (key[6:], page)
            if key.startswith("channel/"):
                return "https://www.redtube.com/channel/%s?page=%d" % (key[8:], page)
            return "https://www.redtube.com/?search=%s&page=%d" % (q, page)
        if site == "tube8":
            if key is None:
                return "https://www.tube8.com/newest/page/%d/" % page
            if key.startswith("model/"):
                return "https://www.tube8.com/pornstar/%s/?page=%d" % (key[6:], page)
            return "https://www.tube8.com/searches.html?q=%s&page=%d" % (q, page)
        if site == "thumbzilla":
            if key is None:
                return "https://www.thumbzilla.com/?page=%d" % page
            if key.startswith("model/"):
                return "https://www.thumbzilla.com/pornstar/%s/?page=%d" % (key[6:], page)
            if key.startswith("channel/"):
                return "https://www.thumbzilla.com/channel/%s/?page=%d" % (key[8:], page)
            return "https://www.thumbzilla.com/search/?query=%s&page=%d" % (q, page)
        if site == "eporner":
            if key is None:
                return "https://www.eporner.com/%d/" % page
            if key.startswith("cat:"):
                return "https://www.eporner.com/cat/%s/%d/" % (quote(key[4:]), page)
            if key.startswith("tag:"):
                return "https://www.eporner.com/tag/%s/%d/" % (quote(key[4:]), page)
            return "https://www.eporner.com/tag/%s/%d/" % (quote(re.sub(r"\s+", "-", key.lower())), page)
        if site == "pornone":
            if key is None:
                return "https://pornone.com/%d/" % page
            return "https://pornone.com/search/?q=%s&page=%d" % (q, page)
        if site == "xhamster":
            if key is None:
                return "https://xhamster.com/newest/%d" % page
            return "https://xhamster.com/search/%s?page=%d" % (q, page)
        if site == "sunporno":
            if key is None:
                return "https://www.sunporno.com/trending/%d/" % page
            if key.startswith("model/"):
                base = "https://www.sunporno.com/pornstars/%s/" % key[6:]
                return base if page <= 1 else base + "%d/" % page
            return "https://www.sunporno.com/tags/%s/%d/" % (quote(key), page)
        if site == "empflix":
            if key is None:
                return "https://www.empflix.com/featured/%d" % page
            return "https://www.empflix.com/search?what=%s&page=%d" % (q, page)
        if site == "pornzog":
            if key is None:
                return "https://pornzog.com/search/?o=recent&page=%d" % page
            if key.startswith("model/"):
                base = "https://pornzog.com/pornstar/%s/" % key[6:]
                return base if page <= 1 else base + "?page=%d" % page
            return "https://pornzog.com/%s/%d/" % (quote(key), page)
        if site == "rule34":
            if key is None:
                return "https://rule34video.com/latest-updates/%d/" % page
            if key.startswith("model/"):
                return "https://rule34video.com/models/%s/%d/" % (key[6:], page)
            return "https://rule34video.com/search/%s/%d/" % (q, page)
        if site == "elitebabes":
            if key is None:
                return "https://www.elitebabes.com/sort/videos/" if page <= 1 else \
                    "https://www.elitebabes.com/sort/videos/page/%d/" % page
            if key.startswith("model/"):
                base = "https://www.elitebabes.com/model/%s/" % key[6:]
                return base if page <= 1 else base + "mpage/%d/" % page
            base = "https://www.elitebabes.com/search/vid/%s/" % quote(key)
            return base if page <= 1 else base + "mpage/%d/" % page
        return ""
    def _tube_list(self, site, page, key=None):
        name, host = self.TUBE[site]
        url = self._tube_url(site, page, key)
        ua = self.DUA if site == "xhamster" else self.UA
        if site == "eporner":
            text = self._fetch_race(url, host + "/", ua=self.UA, marker='class="mb"', minlen=3000)
            items = self._parse_tube(text, site)
            if not items:
                kw = (key or "new").split(":", 1)[-1]
                text = self._fetch_race("https://www.eporner.com/search/%s/%d/" % (quote(kw), page),
                                        host + "/", ua=self.UA, marker='class="mb"', minlen=3000)
                items = self._parse_tube(text, site)
            return items
        marker = {"xhamster": "pageURL", "sunporno": 'class="item',
                  "youporn": 'data-testid="video-box', "tube8": 'data-testid="video-box',
                  "thumbzilla": 'data-testid="video-box', "redtube": 'data-testid="video-box',
                  "empflix": "data-vid=", "pornzog": "thumb-video",
                  "rule34": "item thumb video_", "pornone": "videocard",
                  "elitebabes": "_masonry_"}.get(site)
        _tt0 = time.time()
        text = self._fetch_race(url, host + "/", ua=ua, minlen=5000, marker=marker)
        items = self._parse_tube(text, site)
        if not items and time.time() - _tt0 < 4:  # tv151:第二轮竞速只在首轮快空时跑,慢空不叠等
            text = self._fetch_race(url, host + "/", ua=ua, minlen=5000, marker=marker, timeout=2)
            items = self._parse_tube(text, site)
        return items
    def _card_pic(self, card):
        """卡内封面：thumb图优先，拒绝svg/logo/广告/占位。"""
        cands = []
        for ss in re.findall(r'(?:data-srcset|srcset)=["\']([^"\']+)', card):
            _parts = re.findall(r"(https?://[^\s,]+)\s*(\d+(?:\.\d+)?[xw])?", ss)
            if _parts:
                cands.append(max(_parts, key=lambda x: float(re.sub(r"[^0-9.]", "", x[1] or "1") or 1))[0])
        for attr in ("data-original", "data-src", "data-poster", "data-lazy-src", "src"):
            for u in re.findall(attr + r'=["\'](https?://[^"\']+)', card):
                cands.append(u)
        bad = (".svg", "logo", "avatar", "placeholder", "smartpop", "addto", "hd.svg",
               "/ads/", "banner")
        good = [u.replace("&amp;", "&") for u in cands
                if not any(b in u.lower() for b in bad)
                and not u.lower().split("?")[0].endswith((".mp4", ".webm"))]
        if not good:
            return ""
        for u in good:
            if any(k in u.lower() for k in ("thumb", "screenshots", "/t/", "masonry",
                                            "externulls", "xhcdn", "ypncdn", "rdtcdn",
                                            "t8cdn", "eporner", "sunporno", "empflix",
                                            "pornzog", "rule34", "elitebabes")):
                return u
        return good[0]
    def _parse_tube(self, page_html, site):
        name, host = self.TUBE[site]
        text = (page_html or "").replace("\\/", "/")
        items, seen, seen_pic = [], set(), set()
        def add(url, title, pic, remarks=None):
            if not url or url in seen:
                return
            seen.add(url)  # seen在过滤前add
            title = self._clean(title or "")
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                return
            if len(title) <= 10 and title.replace(" ", "").isalpha():
                id_m = re.search(r"(\d{4,})", url)
                if id_m:
                    title = title + " " + id_m.group(1)
            pic = (pic or "").replace("&amp;", "&")
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            items.append({"vod_id": url, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": remarks or name})
        if site == "xhamster":
            for m in re.finditer(
                    r'"title"\s*:\s*"([^"]+)"[^}]{0,600}?"pageURL"\s*:\s*"(https://xhamster\.com/videos/[A-Za-z0-9-]+)"[^}]{0,400}?"thumbURL"\s*:\s*"([^"]+)"',
                    text):
                add(m.group(2), m.group(1), m.group(3))
                if len(items) >= 60:
                    break
            if items:
                return items
        if site == "elitebabes":
            for m in re.finditer(
                    r'src="(https://cdn\.elitebabes\.com/content/[^"]+_masonry_400\.jpg)"[^>]*>'
                    r'.*?<div class="img-overlay">\s*<p><a href="(https://www\.elitebabes\.com/[^"]+/)">([^<]+)</a>',
                    text, re.S):
                add(m.group(2), m.group(3), m.group(1))
                if len(items) >= 60:
                    break
            return items
        if site == "pornone":
            anchors = list(re.finditer(
                r'<a href="(https://pornone\.com/[^/"]+/[^/"]+/\d+/)" class="[^"]*videocard', text))
            for i, am in enumerate(anchors):
                end = anchors[i + 1].start() if i + 1 < len(anchors) else am.start() + 6000
                card = text[am.start():end]
                url = am.group(1)
                tm = re.search(r'class="titlecont">\s*<div[^>]*>\s*([^<]+)', card) or \
                    re.search(r'<img[^>]*class="[^"]*thumbimg"[^>]*alt="([^"]+)"', card) or \
                    re.search(r'alt="([^"]{4,200})"', card)
                title = self._clean(tm.group(1)) if tm else ""
                if len(title) < 4:
                    parts = [x for x in url.rstrip("/").split("/") if x and not x.isdigit() and "." not in x]
                    title = (parts[-1].replace("-", " ").title() if parts else "PornOne视频")
                pic_m = re.search(r'<img[^>]*class="[^"]*thumbimg"[^>]*src="(https?://[^"]+)"', card) or \
                    re.search(r'src="(https://th-[^"]+/t/\d+/\d+/[^"]+\.jpg)"', card)
                pic = pic_m.group(1) if pic_m else ""
                vid_m = re.search(r"/(\d+)/?$", url)
                if pic and vid_m and ("/%s/" % vid_m.group(1)) not in pic:
                    pic = ""
                dur = re.search(r'class="durlabel">\s*(?:<[^>]+>\s*)*([\d:]+)', card)
                add(url, title, pic, ("PornOne " + self._clean(dur.group(1))).strip() if dur else "PornOne")
                if len(items) >= 60:
                    break
            return items
        markers = {
            "youporn": 'data-testid="video-box', "tube8": 'data-testid="video-box',
            "thumbzilla": 'data-testid="video-box', "redtube": 'data-testid="video-box',  # 模特页属性后带换行
            "eporner": '<div class="mb" data-id=', "pornone": "videocard",
            "sunporno": 'class="item', "empflix": "data-vid=",
            "pornzog": "thumb-video lol2", "rule34": "item thumb video_",
            "xhamster": "itemContent-",
        }
        link_pats = {
            "youporn": r'href="(/watch/\d+/[^"]*)"',
            "tube8": r'href="(/porn-video/\d+/)"',
            "thumbzilla": r'href="(/watch/\d+/[^"]*)"',
            "redtube": r'href="(/\d+)"',
            "eporner": r'href="(/video-[A-Za-z0-9]+/[^"]+/)"',
            "pornone": r'href="(https://pornone\.com/[^/"]+/[^/"]+/\d+/)"',
            "sunporno": r'href="(https://www\.sunporno\.com/v/\d+/[^"]+/)"',
            "empflix": r'href="(https://www\.empflix\.com/[^"]+/video\d+)"',
            "pornzog": r'href="((?:https://pornzog\.com)?/video/\d+/[^"]+/)"',
            "rule34": r'href="(https://rule34video\.com/video/\d+/[^"]+/)"',
            "xhamster": r'(https://xhamster\.com/videos/[A-Za-z0-9-]+)',
        }
        marker = markers.get(site, "")
        cards = text.split(marker)[1:] if marker and marker in text else [text]
        for card in cards:
            card = card[:6000]
            lm = re.search(link_pats[site], card)
            if not lm:
                if site == "pornzog":
                    pm = re.search(r'id="preview-(\d+)-', card)
                    tm = re.search(r'class="title" href="[^"]+/video/\d+/([^/"]+)/', card)
                    if pm and tm:
                        url = "https://pornzog.com/video/%s/%s/" % (pm.group(1), tm.group(1))
                        alt = re.search(r'<img class="thumb"[^>]*alt="([^"]+)"', card)
                        add(url, alt.group(1) if alt else tm.group(1).replace("-", " "),
                            self._card_pic(card))
                    continue
                continue
            path = lm.group(1)
            url = path if path.startswith("http") else host + path
            title = ""
            for pat in [r'class="video-title-text[^"]*"[^>]*title="([^"]+)"',
                        r'class="video-title[^"]*"[^>]*>\s*([^<]+)',
                        r'class="mbtit"><a[^>]*>([^<]+)</a>',
                        r'class="thumb_title">([^<]+)</div>',
                        r'class="title"[^>]*>([^<]+)</a>',
                        r'aria-label="([^"]{8,200})"',
                        r'<a[^>]*class="th"[^>]*title="([^"]+)"',
                        r'<img[^>]*class="[^"]*thumb[^"]*"[^>]*alt="([^"]+)"',
                        r'alt="([^"]{8,200})"']:
                tm = re.search(pat, card)
                if tm:
                    cand = self._clean(tm.group(1))
                    if cand and cand.lower() not in ("quality", "duration", "watch",
                                                     "porn video", "pagination navigation"):
                        title = cand
                        break
            if len(title) < 4:
                parts = [x for x in url.rstrip("/").split("/")
                         if x and not x.isdigit() and "." not in x
                         and x not in ("watch", "porn-video", "video", "v")]
                slug = parts[-1] if parts else ""
                if slug and not re.fullmatch(r"video-[A-Za-z0-9]+", slug):
                    title = slug.replace("-", " ").replace("_", " ").strip().title()
            if not title:
                title = name + "视频"
            pic = self._card_pic(card)
            if site == "pornone" and pic:
                vid_m = re.search(r"/(\d+)/?$", url)
                if vid_m and ("/%s/" % vid_m.group(1)) not in pic:
                    pic = ""
            if site == "pornzog" and pic:
                vid_m = re.search(r"/video/(\d+)/", url)
                tmb = re.search(r"tmb/(\d+)/(\d+)/(\d+)/", pic)
                if vid_m and tmb:
                    joined = (tmb.group(1) + tmb.group(2) + tmb.group(3)).lstrip("0")
                    if joined != vid_m.group(1).lstrip("0"):
                        pic = ""
            dur = re.search(r'class="[^"]*duration[^"]*">\s*(?:<[^>]+>\s*)*([\d:]+)', card) or \
                re.search(r'class="mbtim"[^>]*>([^<]+)<', card) or \
                re.search(r'class="time">([^<]+)<', card)
            remarks = (name + " " + self._clean(dur.group(1))).strip() if dur else name
            add(url, title, pic, remarks)
            if len(items) >= 60:
                break
        return items
    def _parse_teenxy(self, page_html):
        items, seen, seen_pic = [], set(), set()
        text = page_html or ""
        if "404 Not Found" in text or "Best teens of the week" in text:
            return []
        for block in re.findall(r'<p class="item[^"]*">(.*?)</p>', text, re.S):
            m = re.search(r'href="(?:https://teenxy\.com)?(/videos/\d+/[^"]+/)"', block)
            if not m:
                continue
            path = m.group(1)
            if path in seen:
                continue
            seen.add(path)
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
                pic = "https://icdn04.teenxy.com/%s/%s/preview_360p.mp4.jpg" % (pm.group(1), pm.group(2))
            elif pic.startswith("/"):
                pic = self.HOST + pic
            if ".svg" in pic:
                pic = ""
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            dur_m = re.search(r'class="duration">\s*([^<]+)</span>', block)
            items.append({"vod_id": self.HOST + path, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("TEENXY " + (self._clean(dur_m.group(1)) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _parse_xv(self, page_html, host, site_name):
        items, seen, seen_pic = [], set(), set()
        for block in (page_html or "").split("thumb-block")[1:]:
            block = block[:6000]
            m = re.search(r'href="(/video[.-][^"]+)"', block)
            if not m:
                continue
            path = m.group(1)
            if path in seen:
                continue
            seen.add(path)
            title_m = re.search(r'class="title">\s*<a[^>]*title="([^"]+)"', block, re.S) or \
                re.search(r'title="([^"]+)"', block)
            title = self._clean(title_m.group(1)) if title_m else path.split("/")[-1].replace("_", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="(https?://[^"]+)"', block)
            pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            dur_m = re.search(r'class="duration">\s*([^<]+)</span>', block)
            items.append({"vod_id": host + path, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": (site_name + " " +
                                          (self._clean(dur_m.group(1)) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _parse_porntrex(self, page_html):
        items, seen, seen_pic = [], set(), set()
        for block in (page_html or "").split("video-item")[1:]:
            block = block[:6000]
            m = re.search(r'href="(https://www\.porntrex\.com/video/\d+/[^"]+)"', block)
            if not m:
                continue
            url = m.group(1)
            if url in seen:
                continue
            seen.add(url)
            alt_m = re.search(r'alt="([^"]+)"', block)
            title = self._clean(alt_m.group(1)) if alt_m else url.rstrip("/").split("/")[-1].replace("-", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="((?://|https?://)[^"]+\.(?:jpg|webp)[^"]*)"', block)
            pic = pic_m.group(1) if pic_m else ""
            if pic.startswith("//"):
                pic = "https:" + pic
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            dur_m = re.search(r'class="duration[^"]*">\s*([^<]+)<', block)
            items.append({"vod_id": url, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("Porntrex " +
                                          (self._clean(dur_m.group(1)) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _parse_ph(self, page_html):
        items, seen, seen_pic = [], set(), set()
        for block in (page_html or "").split("pcVideoListItem")[1:]:
            block = block[:6000]
            m = re.search(r'href="(/view_video\.php\?viewkey=[^"]+)"[^>]*title="([^"]+)"', block)
            if m:
                path, title = m.group(1), self._clean(m.group(2))
            else:
                m2 = re.search(r'href="(/view_video\.php\?viewkey=[^"]+)"', block)
                if not m2:
                    continue
                path = m2.group(1)
                alt = re.search(r'alt="([^"]+)"', block)
                title = self._clean(alt.group(1)) if alt else "Pornhub视频"
            if path in seen:
                continue
            seen.add(path)
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'<img[^>]+(?:data-src|src)="(https?://[^"]+)"', block)
            pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
            if ".svg" in pic:
                pic = ""
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            dur_m = re.search(r'class="duration">\s*([^<]+)<', block)
            items.append({"vod_id": "https://www.pornhub.com" + path.replace("&amp;", "&"),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("Pornhub " +
                                          (self._clean(dur_m.group(1)) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _txxx_list(self, page, key=None, asian=False, host="txxx.com", label="TXXX"):
        if key:
            url = ("https://%s/api/videos2.php?params=86400/str/relevance/60/search..%d.all..&s=%s"
                   % (host, page, quote(key)))
        elif asian:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/categories.asian.%d.all...jsond"
                   % (host, page))
        else:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/..%d.all...jsond"
                   % (host, page))
        raw = self._fetch_race(url, "https://%s/" % host, marker="videos", n=2, timeout=3)  # 并行竞速，串行重试最慢8秒
        try:
            data = json.loads(raw)
        except Exception:
            return []
        items, seen_pic = [], set()
        for v in data.get("videos") or []:
            title = self._clean(v.get("title") or "")
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic = v.get("scr") or ""
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            items.append({
                "vod_id": "https://%s/videos/%s/%s/" % (host, v.get("video_id"), v.get("dir") or ""),
                "vod_name": title, "vod_pic": pic,
                "vod_remarks": (label + " " + (v.get("duration") or "")).strip(),
            })
        return items
